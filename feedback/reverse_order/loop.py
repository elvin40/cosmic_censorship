"""Control for Theorem 2: x on the stable manifold of a saddle p whose unstable branch returns (attracting homoclinic loop).
omega(x)={p}, chain component = p + loop. Perturbed data leave every small V(p) and return, so M4 (V around the chain component) gives nothing and M4' does."""
import numpy as np
from scipy.integrate import solve_ivp
H=lambda x,y:y*y/2-x*x/2+x**4/4
f=lambda t,z:[z[1],z[0]-z[0]**3-.5*z[1]*H(*z)]
# point of the loop H=0 (the stable manifold of p=0): x=1, y=-sqrt(1/2)
z0=np.array([1.,-np.sqrt(.5)]); assert abs(H(*z0))<1e-15
for e in (1e-2,1e-4,1e-6,1e-8):
    q=solve_ivp(f,[0,400],z0+[0,e],rtol=1e-12,atol=1e-14,max_step=.05)
    r=np.hypot(*q.y); out=np.sum((r[1:]>.3)&(r[:-1]<=.3)); j=np.argmax(r<.05) if (r<.05).any() else -1
    print(f'eps={e:.0e} excursions out of |z|<0.3 up to t=400: {out}; max|z| on t>300: {r[q.t>300].max():.3f}; min|z| on t>300: {r[q.t>300].min():.1e}; max|H| on t>300: {np.abs(H(*q.y[:,q.t>300])).max():.1e}')
