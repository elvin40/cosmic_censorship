"""Repeat a converged result of tori.py on another grid and report swings of phi_c, kappa, drift, flux relation on C (not imposed), and N.
usage: GRID=ne,k,eps,q,nt,K refine.py source_tag(npz in data/, made with default grid unless its name ends with the grid)"""
import sys,os; sys.dont_write_bytecode=True; import numpy as np, tori as t; o=t.o
def grid_of(tag): 
    p=tag.split('_g'); return tuple(float(v) for v in p[1].split('_')) if len(p)>1 else (10,12,.05,4,48,6)
def describe(p,X,q,tag,full_=True):
    """fields along the orbit on a fine time grid by the flow itself"""
    M=len(X); K=t.K; n=t.NT//K; sub=4; T=np.repeat(q if p.kind=='laps' else np.full(M,q[0]),K)/K; hs=[]; ts=[]; x=X.reshape(M*K,-1); S=np.eye(t.nx)
    Hs=[x]; 
    for s in range(n*sub): Hs.append(t.flow(Hs[-1],T/(n*sub),1,False)[0])
    Hs=np.array(Hs).transpose(1,0,2); c=0.; hc=[]; aC=[]; tt=[]; F=[]; tau=0.; yy=[]
    for i in range(M*K):
        seg=Hs[i]; f=o.rhs(seg); _,G,_=o.fields(seg); off=(hc[-1]-seg[0,0]) if hc else 0.; hc+=list(seg[:-1,0]+off); hc.append(seg[-1,0]+off); a=G[:,-1]-1; aC+=list(a); F+=list(f@o.A[-1]); tt+=list(tau+np.linspace(0,T[i],n*sub+1)); tau+=T[i]
    hc,aC,tt,F=map(np.array,(hc,aC,tt,F)); kap=np.trapezoid(aC,tt)/tau; c0=hc[-1]-hc[0]; z2=np.trapezoid(F**2,tt)/tau
    keep=np.r_[True,np.diff(tt)>1e-12]; h1=hc[keep][:-1]; h3=np.r_[h1,h1+c0,h1+2*c0]; e=np.where((h3[1:-1]-h3[:-2])*(h3[2:]-h3[1:-1])<0)[0]+1; e=e[(e>=len(h1))]; sw=np.diff(h3[e]); t3=np.r_[tt[keep][:-1],tt[keep][:-1]+tau]; m=np.where((h1!=h1))[0]
    ne=len([1 for k in np.where((h3[1:-1]-h3[:-2])*(h3[2:]-h3[1:-1])<0)[0]+1 if len(h1)<=k<2*len(h1)]); print('%s | nx %d | total period %.5f drift per period %+.5f per unit %.5f kappa %.6f <zeta^2> %.6f (must agree) a_C in [%.3f,%.3f] | extrema of phi_c per period %d swings %s'%(tag,o.nx,tau,c0,c0/tau,kap,z2,aC.min(),aC.max(),ne,np.round(sw[:ne],4)),flush=True)
    E,S,_=t.flow(x,T,n); k=min(24,t.nx); Q=np.linalg.qr(np.random.default_rng(0).normal(size=(t.nx,k)))[0]; R_=[]
    for r in range(40):
        L=np.zeros(k)
        for i in range(M*K): Q,R=np.linalg.qr(S[i]@Q); L+=np.log(abs(np.diag(R)))
        R_.append(L/tau)
    r=np.mean(R_[-15:],0); print('   rates',np.round(r[:14],4),'shift 1-kappa %.4f'%(1-kap),flush=True); return dict(P=tau,c0=c0,kappa=kap,swings=sw[:ne],rates=r)
if __name__=='__main__':
    src=sys.argv[1]; z=np.load(t.D+'/data/%s.npz'%src); g=grid_of(src); X,q=z['X'],z['q']; kind='laps' if src.startswith('laps') else 'torus'; p=t.Prob(kind,len(X))
    if os.environ.get('GRID'):
        o0=t.full.S(9,int(g[0]),int(g[1]),g[2],X1=1.); assert int(g[5])==t.K; X=X@o0.ev(np.minimum(o.x,1.)).T; tag=src.split('_g')[0]+'_g'+os.environ['GRID'].replace(',','_')
        X,q,h,why=t.newton(p,X-X[:,:,:1],q,tag); print(tag,why)
    else: tag=src
    describe(p,X,q,tag)
