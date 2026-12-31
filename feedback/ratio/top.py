"""Largest ratios: three resolutions, kappa and kappa/K at fixed labels, down to 1-s/s*=1e-10. top.log"""
from data import *
from multiprocessing import get_context
def job(z):
    k,eps,N=z;c,ex=centre(k,eps);v=grid(k,N,c,eps,ex);h=L[k][1](v+1e-300);t=thr(v,h,1e-15);h=h*t*(1-eps);C,K,kap,A,_=d(v,h,h);J=np.arange(N//25,N);j=J[np.argmax(A[0,J])];i=int(A[1,j]);m=J[np.argmin(A[23,J])]
    if C: return z,'code',C
    return '%-16s eps %.0e N %4d rho %.5f at v %.3f y %.4f (v* %.4f) K %.4f P %.4g kappa %.4g kappa/K %.3f | min over all (y,v) kappa/K %.4f at v %.4f, max drawdown %.4f'%(k,eps,N,A[0,j],v[j],v[i],c,A[14,j],A[2,j],A[2,j]-A[3,j],(A[2,j]-A[3,j])/A[14,j],A[23,m],v[m],A[5,J].max())
if __name__=='__main__':
    with get_context('fork').Pool(8) as p:
        for r in p.imap(job,[(k,e,N) for k in ('ker_0.05_1_1.5','dbl3_-0.001','far_9_0.4_0.1','echo1') for e in (1e-2,1e-4,1e-6,1e-8,1e-10) for N in (401,801,1601)]): print(r,flush=True)
