"""Where is dK/dh negative, and which nondecreasing F gives dK[F]<0: profile of cumulative sums at the violating case."""
from mid import *
for N in (400,800):
    v=lin(N);h=rnd(np.random.default_rng(14),v,'echo2');h=h*thr(v,h,1e-11)*.9999;z=0*v;K,G,_=grad(v,h,z);t=1e-3;G0=grad(v,t*h,z)[1]/t;i=np.argsort(-h);A,B=np.cumsum(G[i]),np.cumsum(G0[i]);L=h[i]
    k=np.linspace(0,N,41).astype(int)[1:-1];print(N,'K',K);print(' '.join('%.4f:%.4g/%.3g'%(L[j],A[j],B[j]) for j in k))
    print('min dK[step]',A[:-1].min(),'at level',L[np.argmin(A[:-1])],'fraction',np.argmin(A[:-1])/N,'points above level: v in',np.sort(v[i[:np.argmin(A[:-1])+1]])[[0,-1]],'max',A.max(),'total h.dK',h@G)
