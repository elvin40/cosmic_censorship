"""S-lemma test by inertia: M = a a^T - g G - mu(u u^T - g0 I) >= 0 for some mu>0, in the eigenbasis of G. neg(M)=neg(D)+neg(K)-1, D=mu g0-g s, K=-C^-1-V^T D^-1 V, V=(a,u), C=diag(1,-mu) (Haynsworth). All grid functions; the direction e has s=a=u=0 and gives no condition."""
import numpy as np
def prep(M,ue,ux): G=M.T@M; s,U=np.linalg.eigh((G+G.T)/2); return np.maximum(s,0),U.T@(M.T@ux),U.T@ue
def ok(p,g0,g,nm=400):
    s,a,u=p; aa=a@a; L=np.linspace(-9,4,nm)
    for _ in range(3):
        mu=aa*np.exp(L); D=mu[:,None]*g0-g*s[None]; D=np.where(D==0,1e-300,D); n=(D<0).sum(1); k11=-1-(a*a/D).sum(1); k22=1/mu-(u*u/D).sum(1); k12=-(a*u/D).sum(1); tr=k11+k22; de=k11*k22-k12**2; nk=np.where(de<0,1,np.where(tr<0,2,0)); neg=n+nk-1
        if (neg==0).any(): return True
        i=np.where(neg==neg.min())[0]; L=np.linspace(L[max(i[0]-1,0)],L[min(i[-1]+1,nm-1)],nm)
    return False
def maxexit(M,ue,ux,g0,F=None):
    p=prep(M,ue,ux)
    if not ok(p,g0,1e-4): return 0.
    lo,hi=1e-4,1.
    while hi-lo>5e-5: m=(lo+hi)/2; lo,hi=(m,hi) if ok(p,g0,m) else (lo,m)
    return lo
def thresh(M,ue,ux,gx,F=None):
    p=prep(M,ue,ux); lo,hi=0.,1.
    while hi-lo>5e-5: m=(lo+hi)/2; lo,hi=(lo,m) if ok(p,m,gx) else (m,hi)
    return hi
if __name__=='__main__':
    import time; from chainlib import Sol,prepare,segs,red; import lib
    s=prepare(Sol('4').prep()); S=segs(s.b,'4',360); k=s.ks[3]; M=red(S[k],s.fr[k],s.fr[k+1])
    for U in (s.aL,s.aR): t=time.time(); x=lib.maxexit(M,U[k],U[k+1],.4,s.fr[k]),lib.thresh(M,U[k],U[k+1],.4,s.fr[k]); t1=time.time(); y=maxexit(M,U[k],U[k+1],.4),thresh(M,U[k],U[k+1],.4); print('eigenvalue test',x,'%.1f s'%(t1-t),'inertia test',y,'%.2f s'%(time.time()-t1)); assert abs(x[0]-y[0])<2e-3 and abs(x[1]-y[1])<2e-3
