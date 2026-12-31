"""Numerical test of sinh(pi*w)=|b sin(pi a)|, w=|a| sinh(delta_inf): regular-axis homogeneous Ernst solution
E(tau p,tau q)=tau^{2a}E.  Upper half plane metric d delta^2+cosh^2(delta) dg^2; delta(0)=asinh(b)."""
import numpy as np
from scipy.integrate import solve_ivp
def run(a,b,Y=14):
    def f(y,z):
        d,dp,g=z; T=1/np.tanh(2*y)
        # g = g'
        return [dp,-2*T*dp+np.sinh(d)*np.cosh(d)*(g*g-4*a*a),-2*T*g-2*np.tanh(d)*dp*g+4*a]
    y0=1e-4; d0=np.arcsinh(b); d2=-2*a*a*np.sinh(d0)*np.cosh(d0)   # d''(0)*2=-4a^2 sh ch
    s=solve_ivp(f,[y0,Y],[d0+d2*y0**2/2,d2*y0,2*a*y0],rtol=1e-11,atol=1e-13,method='DOP853')
    d,dp,g=s.y; y=s.t
    I=np.tanh(2*y)*(4*a*a*np.cosh(d)**2+dp**2+np.cosh(d)**2*g*g)-4*a*np.cosh(d)**2*g
    return d[-1],np.abs(I).max()
for a in (-.4,-.8,-1,-1.1,-np.sqrt(1.5),-np.sqrt(5/3),-1.4,.7,-2.3):
    for b in (.1,1,5):
        d,I=run(a,b); print('a=%.4f b=%.1f delta_inf=%+.7f sinh(pi|a|sinh d)=%+.7f  b sin(pi a)/a*|a|..=%+.7f  first integral %.1e'%(a,b,d,np.sinh(np.pi*abs(a)*np.sinh(d)),b*np.sin(np.pi*abs(a)),I))
