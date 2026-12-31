"""minimum of 2c1c3/c2^2 (needs >=1) and of c3/(c1^3) over phi_v of degree<=deg-1 in dimension D, label (y,1)"""
from dimser import *
import numpy as np,sys
from scipy.optimize import minimize
deg=int(sys.argv[1]);p0=lambda co:sum((q*(Y+X)**k for k,q in enumerate(co)),Z)
cheb=np.zeros((deg,deg));
import numpy.polynomial.chebyshev as C
for k in range(deg):
    s=C.cheb2poly([0]*k+[1]);t=np.polynomial.polynomial.Polynomial(s)(np.polynomial.polynomial.Polynomial([-1,2])).coef;cheb[k,:len(t)]=t
def val(z,D,y):
    co=(z/np.linalg.norm(z))@cheb;c=dcoeffs(p0([fmpq(int(round(q*10**9)),10**9) for q in co]),3,D);return [E(q,y,1) for q in c],co
for D in (sys.argv[2].split(',') if __name__=='__main__' else ()):
    for y in (fmpq(1,10),fmpq(7,10),fmpq(1)):
        for nm,f in (('2c1c3/c2^2',lambda a:float(2*a[0]*a[2]/a[1]**2) if a[1]!=0 else 1e9),('c3/c1^3',lambda a:float(a[2]/a[0]**3))):
            rng=np.random.default_rng(0);b=(9e99,)
            for t in range(4):
                r=minimize(lambda z:f(val(z,D,y)[0]),rng.normal(size=deg),method='Nelder-Mead',options=dict(maxfev=250))
                if r.fun<b[0]: b=(float(r.fun),r.x)
            a,co=val(b[1],D,y);print('D',D,'y',y,nm,'min %.4f'%b[0],'c2/c1^2 there %.3f'%float(a[1]/a[0]**2),flush=True)
