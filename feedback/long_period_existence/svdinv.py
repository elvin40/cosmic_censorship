"""Singular values of the inverse on the 84 residuals of inv.py. Response fields are stored on a subgrid (40 points equally spaced in xi=log(1+X)/log(1+1/rho_c), 96 times) in res/resp_<name>.npz.
usage: svdinv.py name=path ... (computes missing files, then prints)"""
from inv import *
def grid(s,h,H,d,xi):
    o=np.zeros((96,40)); T=(np.arange(96)+.5)/96; sg=(s.sb[:-1,None]+s.ds[:,None]*s.c).ravel(); d=d[:,1:].reshape(-1,s.nx); x=xi.reshape(-1,s.nx)
    for i,t in enumerate(T): k=np.searchsorted(sg,t).clip(0,len(sg)-1); o[i]=np.interp(np.linspace(0,1,40),x[k],d[k])
    return o
if __name__=='__main__':
    os.makedirs(D+'/res',exist_ok=True)
    for a in sys.argv[1:]:
        nm,f=a.split('='); out=D+'/res/resp_%s.npz'%nm
        if not os.path.exists(out):
            s0,h0,H=load(f); n=DDSol(s0.ne,s0.k,s0.eps,s0.N,s0.q,s0.sb,s0.br); z=np.load(f+'.npz'); h=np.stack([h0,z['hl'] if 'hl' in z.files else 0*h0],-1); lib_.setbeta(ct.c_double(0.),ct.c_double(0.),0); lib_.setshift(ct.c_double(0.)); n.tr=[]; xi,tau,hx,ht,rm=blocks(s0,h0,H)
            R=np.array([H*s0.ds[:,None,None]*np.einsum('ij,njx->nix',s0.a,hx[b]*ht[j][...,None]*(1 if q==0 else np.cos(2*np.pi*xi*(NB-1)))) for j in range(NT) for b in range(NB) for q in range(SH)])
            dh,dH,r,ex=n.step(h,[H,float(z['Hl']) if 'Hl' in z.files else 0.],-1.,None,R); 
            xb=np.minimum(np.rint(xi*(NB-1)).astype(int),NB-1); tb=np.rint(tau*NT).astype(int)%NT; G=np.zeros((NT,NB,NT,NB,SH)); dHs=np.zeros((NT,NB,SH))
            for i,(d,e) in enumerate(ex):
                j,b,q=i//(NB*SH),(i//SH)%NB,i%SH; dHs[j,b,q]=e; v=abs(d[:,1:])
                for J in range(NT):
                    for B in range(NB): m=(xb==B)&(tb==J)[...,None]; G[J,B,j,b,q]=v[m].max() if m.any() else 0
            np.savez(D+'/res/inv_%s.npz'%nm,G=G,dH=dHs,H=H,rm=rm,res=r); print(nm,'self step %.1e dH %.1e rss %d'%(abs(dh).max(),dH,rss()),flush=True)
            np.savez(out,H=H,Y=np.array([grid(s0,h0,H,d,xi) for d,e in ex]).astype('f8'),dH=np.array([e for d,e in ex]),self=abs(dh).max())
        z=np.load(out); Y=z['Y'].reshape(84,-1)/np.sqrt(96*40)/1.; sv=np.linalg.svd(Y,compute_uv=False); U,S,Vt=np.linalg.svd(Y,full_matrices=False); Y1=Y-np.outer(Y@Vt[0],Vt[0]); print(nm,'H %.3f singular values (rms response per unit residual):'%float(z['H']),' '.join('%.1e'%v for v in sv[:14]),'| number above 10, 100, 1000:',*[int((sv>c).sum()) for c in (10,100,1000)],'| dH carried by the first direction: cos %.3f'%(abs(U[:,0]@z['dH'])/np.linalg.norm(z['dH'])),flush=True)
