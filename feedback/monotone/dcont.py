"""continuation of the minimizer of 2c1c3/c2^2 from D=8 down to D=4, polynomials phi_v of degree deg-1 at the label (y,1)"""
import sys;dg,Y0,sd=sys.argv[1:4];sys.argv=[sys.argv[0],dg,'']
from qmin import *
y=fmpq(*map(int,Y0.split('/')));import time;t0=time.time()
f=lambda D:(lambda z:(lambda q:float(2*q[0]*q[2]/q[1]**2) if q[1]!=0 else 1e9)(val(z,D,y)[0]))
def opt(D,z,k):
    r=minimize(f(D),z,method='Nelder-Mead',options=dict(maxfev=k,adaptive=True));return float(r.fun),r.x/np.linalg.norm(r.x)
z0=np.linalg.lstsq(cheb.T,np.pad([1716,-5548,6265,-2412],(0,deg-4)).astype(float),rcond=None)[0];z=z0/np.linalg.norm(z0);rng=np.random.default_rng(int(sd));z=z+.05*rng.normal(size=deg)
for D in ((8,1),(7,1),(13,2),(6,1),(11,2),(5,1),(9,2),(4,1)):
    D=fmpq(*D);m,z=opt(D,z,500);m,z=opt(D,z,250);print('deg',deg,'y',y,'D',D,'min %.4f'%m,[int(round(q*1000)) for q in z@cheb],'%.0fs'%(time.time()-t0),flush=True)
