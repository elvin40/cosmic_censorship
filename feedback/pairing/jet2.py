"""Attacks on Hess K >= Hess K2. (a) double-threshold, rough, below-C^1 and packet lines of sigma.py at 0.9, 0.99, 0.999 of threshold; (b) local search over h (12 cosines) for the smallest (min eigenvalue-1)/K on the last ray; re-evaluated with 24 functions at 200,400 rays."""
from jet import *
import sigma as SG
def me(v,h,B,J):
    H,g,K0=hess(v,h,B,J);W,_,_=hess(v,0*h,B,J);o=[]
    for q in range(len(J)): w,U=sl.eigh(W[q]);m=w>1e-6*w[-1];T=U[:,m]/np.sqrt(w[m]);o.append((sl.eigvalsh(T.T@H[q]@T)[0],sl.eigvalsh(T.T@(H[q]-np.outer(g[q],g[q]))@T)[0],K0[q],v[J[q]]))
    return np.array(o)
def lj(a):
    k,x,N=a;v=SG.grid(k,N);h=SG.data(k,v);h=h*EL.thr(v,h,1e-10)*x;R=v[-1];p=np.abs(h).max();B=np.array([p*np.cos(np.pi*i*v/R) for i in range(1,12)]+[h]);J=np.unique(np.linspace(N//4,len(v)-1,9).astype(int));o=me(v,h,B,J);i=np.argmin(o[:,0]);j=np.argmin(o[:,1]);return 'line %s s/s* %g N %d: Hess K min %.4f at V %.3f K %.3g | minus dK dK min %.4f at V %.3f K %.3g'%(k,x,N,o[i,0],o[i,3],o[i,2],o[j,1],o[j,3],o[j,2])
C=lambda v,n:np.array([np.cos(np.pi*i*v/2) for i in range(1,n)])
def sj(a):
    sd,x=a;g=np.random.default_rng(sd);v=np.linspace(0,2.,121);b=C(v,13);J=np.array([120])
    def f(c): h=c@b;h=h*EL.thr(v,h,1e-5)*x;o=me(v,h,b*np.abs(h).max(),J)[0];return (o[0]-1)/o[2]
    c=g.normal(size=12)*np.exp(-np.arange(12)/g.uniform(2,15));y=f(c);y0=y;sg=.3
    for _ in range(250):
        d=c+sg*np.abs(c).max()*g.normal(size=12)*(g.random(12)<.4);z=f(d)
        if z<y: y,c=z,d;sg*=1.2
        else: sg=max(sg*.95,.005)
    o=[]
    for N in (200,400): w=np.linspace(0,2.,N+1);h=c@C(w,13);h=h*EL.thr(w,h,1e-7)*x;q=me(w,h,C(w,25)*np.abs(h).max(),np.array([N]))[0];o.append('(%.4f, eig %.4f, K %.3g)'%((q[0]-1)/q[2],q[0],q[2]))
    return 'search seed %d s/s* %g: start %.3f end %.4f | re-evaluated '%(sd,x,y0,y)+' '.join(o)
if __name__=='__main__':
    ks=[k for k in SG.lines() if k[:3] in('dbl','rou','pow','log','pac')]
    with get_context('fork').Pool(4) as P:
        for r in P.imap(sj,[(s,x) for s in range(2,4) for x in (.3,.9)]): print(r,flush=True)
        for r in P.imap(lj,[(k,x,N) for N in (300,600) for k in ks for x in (.9,.99,.999)]): print(r,flush=True)
