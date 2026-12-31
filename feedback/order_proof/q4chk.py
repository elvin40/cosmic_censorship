"""Independent check of a negative one-cone quartic rate: profile from q4lim, smoothed by a cubic spline in log x, shifted to x -> S x, evaluated from the original definition (q4.rate) on graded r grids."""
import sys,warnings;warnings.filterwarnings('ignore')
from q4 import *
from scipy.interpolate import CubicSpline
x0,z0,_=np.load('lim_3000_320.npy');u=CubicSpline(np.log(x0),x0*z0)   # u=m
u0=float(z0[0])
def field(r,S):
    x=r/np.maximum(1-r,1e-300)/S;lx=np.log(np.clip(x,x0[0],x0[-1]));m=np.where(x<x0[0],z0[0]*x,np.where(x>x0[-1],u(np.log(x0[-1])),u(lx)))
    mx=np.where(x<x0[0],z0[0],np.where(x>x0[-1],0,u(lx,1)/np.maximum(x,1e-300)))   # dm/dx (scaled)
    sig=(x+1/S);return m-sig*mx
for S in (1e2,1e4):
    for N in (1000,2000,4000):
        r=np.unique(np.r_[0,1-np.geomspace(1e-9,1,N),1.]);f=field(r,S);R=rate(f,f,r)
        F=ct(f,r,initial=0);phi=np.where(r>0,F/np.maximum(r,1e-300),f[0]);t2=(f-phi)**2;A=ct(t2,r,initial=0);x=r/np.maximum(1-r,1e-12)
        nrm=2*tr(A*np.minimum(x,1e9)*t2,r)
        print(S,N,'rate %.6e norm %.4e ratio %.5f'%(R,nrm,R/nrm),flush=True)
