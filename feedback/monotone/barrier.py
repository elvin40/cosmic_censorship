"""adversarial: minimum over polynomial data (degree deg) and labels (y,1) of the logarithmic derivative (1-y) dS3/dy / S3 and of (1-y) dR3/dy/(R3-1/2)"""
from ex2 import *;import numpy as np,sys
from scipy.optimize import minimize
import numpy.polynomial.chebyshev as C
deg=int(sys.argv[1]);b=2*(Y+X)-1;P=[ctx.constant(1),b]
for _ in range(deg):P.append(2*b*P[-1]-P[-2])
ys=[fmpq(i,50) for i in range(1,50)]
def ld(z):
    z=z/np.linalg.norm(z);h=sum((fmpq(int(round(q*10**6)),10**6)*P[k+1] for k,q in enumerate(z)),ctx.constant(0));c=coeffs(h,3);D=[dv(p) for p in c];o=[]
    for y in ys:
        a=[E(p,y,1) for p in c];d=[E(p,y,1) for p in D];x=a[1]/a[0];S=a[2]-a[1]*x/2;t=d[2]-x*d[1]+x*x*d[0]/2
        r=a[0]*a[2]/a[1]**2;rp=r*(d[0]/a[0]+d[2]/a[2]-2*d[1]/a[1]);o.append((float((1-y)*t/S),float((1-y)*rp/(r-fmpq(1,2))),float(y)))
    return o
if __name__=='__main__':
    for w in (0,1):
        rng=np.random.default_rng(int(sys.argv[2]));bst=(9,)
        for t in range(int(sys.argv[3])):
            r=minimize(lambda z:min(q[w] for q in ld(z)),rng.normal(size=deg),method='Nelder-Mead',options=dict(maxfev=250))
            if r.fun<bst[0]: bst=(float(r.fun),r.x/np.linalg.norm(r.x))
        print('deg',deg,('x S3p/S3','x R3p/(R3-1/2)')[w],min((q[w],q[2]) for q in ld(bst[1])),[round(float(q),4) for q in bst[1]],flush=True)
