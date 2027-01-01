"""Inverse of the linearized periodic problem (unknowns: h and H; phase fixed), split by the place of the residual and the place of the response.
Residual S of h_t=f: partition of unity, NB hats in xi=log(1+X)/log(1+1/rho_c(t)) (0 = core, 1 = past cone) times NT hats in time after the minimum of rho_c (antiperiodic), each with SH shapes. Response: sup of |dh| per block.
usage: inv.py name=path ... ; output res/inv_<name>.npz (skipped if present)"""
import sys,os; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('TH','4'); os.environ['OMP_NUM_THREADS']='1'; os.environ['VECLIB_MAXIMUM_THREADS']='1'; sys.path[:0]=[D+'/../solution_6']
from ddsolve import *; from seed import clock
NB,NT,SH=7,6,2
def blocks(s,h,H):
    g,lz,v=clock(s,h,H); rc=np.exp(lz[:-1])/2; t0=g[rc.argmin()]; sig=(s.sb[:-1,None]+s.ds[:,None]*s.c); r=np.interp(sig,g[:-1],rc); xi=np.log1p(s.x/r[...,None])/np.log1p(1/r[...,None]); tau=(sig-t0)%1.; wr=np.where(sig<t0,-1.,1.)   # field sign continues antiperiodically
    hx=np.clip(1-abs(xi*(NB-1)-np.arange(NB)[:,None,None,None]),0,None); u=tau*NT; ht=np.array([np.clip(1-abs(u-j),0,None)+(-np.clip(1-abs(u-j-NT),0,None) if j==0 else 0) for j in range(NT)])*wr
    return xi,tau,hx,ht,rc.min()
if __name__=='__main__':
    os.makedirs(D+'/res',exist_ok=True)
    for a in sys.argv[1:]:
        nm,f=a.split('='); out=D+'/res/inv_%s.npz'%nm
        if os.path.exists(out): continue
        t=time.time(); s0,h0,H=load(f); n=DDSol(s0.ne,s0.k,s0.eps,s0.N,s0.q,s0.sb,s0.br); z=np.load(f+'.npz'); h=np.stack([h0,z['hl'] if 'hl' in z.files else 0*h0],-1); lib_.setbeta(ct.c_double(0.),ct.c_double(0.),0); lib_.setshift(ct.c_double(0.)); n.tr=[]
        xi,tau,hx,ht,rm=blocks(s0,h0,H); R=[]
        for j in range(NT):
            for b in range(NB):
                for q in range(SH): S=hx[b]*ht[j][...,None]*(1 if q==0 else np.cos(2*np.pi*xi*(NB-1))); R.append(H*s0.ds[:,None,None]*np.einsum('ij,njx->nix',s0.a,S))
        dh,dH,r,ex=n.step(h,[H,float(z['Hl']) if 'Hl' in z.files else 0.],-1.,None,np.array(R)); xb=np.minimum(np.rint(xi*(NB-1)).astype(int),NB-1); tb=np.rint(tau*NT).astype(int)%NT; G=np.zeros((NT,NB,NT,NB,SH)); dHs=np.zeros((NT,NB,SH)); F=[]
        for i,(d,e) in enumerate(ex):
            j,b,q=i//(NB*SH),(i//SH)%NB,i%SH; dHs[j,b,q]=e; v=abs(d[:,1:])
            for J in range(NT):
                for B in range(NB): m=(xb==B)&(tb==J)[...,None]; G[J,B,j,b,q]=v[m].max() if m.any() else 0
        np.savez(out,G=G,dH=dHs,H=H,rm=rm,selfstep=np.sqrt((dh**2).mean()),selfdH=dH,res=r); print(nm,'H %.4f step from the stored state rms %.1e dH %.1e; sup norm of the inverse >= %.2e; %.0fs rss %d'%(H,np.sqrt((dh**2).mean()),dH,G.max(-1).sum((2,3)).max(),time.time()-t,rss()),flush=True)
