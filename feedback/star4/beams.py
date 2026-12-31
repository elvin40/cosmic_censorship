"""Three-beam example (STAR4.md 5.2). Beam 2 passes beam 1 (null, opposite direction, energy s^2 E1) at distance d, travels L, meets beam 3 head-on.
Checks the deflection tan(a/2)=4E/d by integrating a null geodesic of the smoothed shock metric -du dv + dx^2 + Phi(x) f(u) du^2, Phi=-8E log|x|, then lists the outcome."""
import numpy as np
from scipy.integrate import solve_ivp
def slope(E,d,eps=1e-3):
    f=lambda u:np.exp(-u*u/2/eps**2)/eps/np.sqrt(2*np.pi)
    s=solve_ivp(lambda u,y:[y[1],.5*(-8*E/y[0])*f(u)],(-10*eps,10*eps),[d,0],max_step=eps/5,rtol=1e-10,atol=1e-12)
    return s.y[1,-1]
assert abs(slope(1.,100.)/(-4/100)-1)<1e-4     # dx/du=-4E/d ; for the opposite ray tan(a/2)=|dx/du|
E,d,L=1.,100.,1000.
shift=lambda s2:L*np.tan(2*np.arctan(4*E*s2/d))
off=shift(1.)                                   # aim chosen so that the hit is exact at s=1
print('deflection shift at s=1: %.1f E'%off)
for bc in(3.2,5.,8.):                          # critical impact parameter in units of the beam energy s^2 E
    g=np.linspace(.05,12,240000);hit=np.abs(shift(g)-off)<bc*g;safe=d>bc*g
    e=np.flatnonzero(np.diff(hit.astype(int)));print('b_c = %.1f s^2E: collision traps for s^2 in'%bc,np.round(g[e],3),'; beams 1,2 stay apart (d>b_c s^2E) up to s^2 = %.1f'%g[safe].max())
