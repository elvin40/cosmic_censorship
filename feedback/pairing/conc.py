"""Follow-up: Hess K - dK dK^T on lines where jet2.py reports negative values; grid clustered at the first singular ray, 300 to 1600 rays; near-threshold rays."""
from jet2 import *
def cj(a):
    k,x,N=a;v0=SG.grid(k,800);h0=SG.data(k,v0);c=v0[dn.run(v0,h0*EL.thr(v0,h0)*1.0005)[1]-1];R=v0[-1];v=dn.grid(R,N,c,1e-3,.6);h=SG.data(k,v);h=h*EL.thr(v,h,1e-11)*x;p=np.abs(h).max();B=np.array([p*np.cos(np.pi*i*v/R) for i in range(1,8)]+[h]);J=np.unique(np.r_[np.linspace(N//3,N-1,6).astype(int),np.searchsorted(v,np.clip(c*np.array([.99,.999,1.,1.001,1.01]),0,R*.9999))])
    H,g,K0=hess(v,h,B,J);W,_,_=hess(v,0*h,B,J);o=[]
    for q in range(len(J)):
        w,U=sl.eigh(W[q]);m=w>1e-6*w[-1];T=U[:,m]/np.sqrt(w[m]);A=T.T@H[q]@T;y=T.T@g[q];o.append((sl.eigvalsh(A)[0],float(y@np.linalg.solve(A,y)),v[J[q]],K0[q]))
    o=np.array(o);i=np.argmax(o[:,1]);return '%s s/s* %g N %d v* %.4f: min eig Hess K %.4f | max of dK (Hess K)^-1 dK (concavity of e^-K needs <=1): %.4f at V %.4f K %.3g'%(k,x,N,c,o[:,0].min(),o[i,1],o[i,2],o[i,3])
if __name__=='__main__':
    with get_context('fork').Pool(4) as P:
        for r in P.imap(cj,[(k,x,N) for k in ('pow0.7','pow0.4','pow0.15','rough2','rough0','control','rand3','dbl1_-0.001','ker') for x in (.99,.999,.9999) for N in (300,600,1200)]): print(r,flush=True)
