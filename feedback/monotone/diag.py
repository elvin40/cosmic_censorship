"""search on the diagonal limit y->v=1: lim c_n'/x, exact polynomials divided by x. minimize S3 form = c3'-xi c2'+xi^2 c1'/2, xi=c2/c1, normalized by the sum of absolute values; same for S5"""
from ex2 import *
import numpy as np,sys
from scipy.optimize import minimize
from exactser import divx
def diagvals(co,n):
    v=Y+X;h=sum((q*v**(k+1) for k,q in enumerate(co)),ctx.constant(0));c=coeffs(h,n)
    return h,c,[E(p,1,1) for p in c],[E(divx(dv(p)),1,1) for p in c]
def J(co,n=3):
    h,c,a,d=diagvals(co,n);m=[F[k]*q for k,q in enumerate(a)];p=[F[k]*q for k,q in enumerate(d)]
    if m[0]==0: return 1.
    if n==3:
        x=m[1]/m[0];t=[p[2],-2*x*p[1],x*x*p[0]]
        return float(sum(t)/sum(abs(q) for q in t))
    s,t=schur(m,p);return float(t/(abs(p[4])+m[4]/m[0]*p[0]+fmpq(1,10**30)))
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 0);n=int(sys.argv[1])
    for deg in map(int,sys.argv[2].split(',')):
        best=(9,)
        for t in range(6):
            r=minimize(lambda z:J([fmpq(int(round(q*10000)),10000) for q in z],n),rng.normal(size=deg)*2,method='Nelder-Mead',options=dict(maxfev=500,initial_simplex=None))
            if r.fun<best[0]: best=(r.fun,[int(round(q*10000)) for q in r.x])
        print('deg',deg,'n',n,'min normalized form',best,flush=True)
