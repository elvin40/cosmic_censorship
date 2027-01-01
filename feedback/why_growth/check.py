"""Checks: (1) shift term d_c m|_r = (1-mu)(theta^2-zeta^2) r_v/2 on the closed form K=1/3; (2) balance identity of Theorem 2 for mass profiles on two rays;
(3) trapping when the excess loss is below the excess mass; (4) neutral model flows."""
import numpy as np
from scipy.integrate import solve_ivp
# (1) flat FRW, alpha=s^(1/2), s=-eta, ingoing ray R=s+c, r=s^(1/2)R, m=r^3/(8 s^3)
def m(c,r):
    s=r**(2/3)
    for _ in range(60): s-=(s**.5*(s+c)-r)/(1.5*s**.5+.5*c*s**-.5)
    return r**3/(8*s**3)
for r in (1,1e-2,1e-4,1e-6):
    e=1e-4*r**(2/3); num=(m(e,r)-m(-e,r))/(2*e); ex=.5*.75*(8/3)*.25*r**(1/3); assert abs(num/ex-1)<1e-6; print('r %.0e  d_c m %.6e  formula %.6e'%(r,num,ex))
# (2) dm/dr = (1-2m/r) z^2/2; L=log r. The solution that reaches r=0 untrapped attracts for increasing r: start at r=e^-40 with mu=0.3
zf=lambda L:.62*np.cos(1.8*L)+.3; zg=lambda L:zf(L)+.15*np.sin(.7*L+1)
L0=-40.; tol=dict(rtol=1e-11,atol=1e-30,method='DOP853',dense_output=True)
ray=lambda z:solve_ivp(lambda L,y:[np.exp(L)*(1-2*y[0]*np.exp(-L))*z(L)**2/2],(L0,0),[.15*np.exp(L0)],**tol).sol
mf,mg=ray(zf),ray(zg); L=np.linspace(L0,0,400001); F,G=mf(L)[0],mg(L)[0]; r=np.exp(L); D0=G[-1]-F[-1]
I=np.r_[0,np.cumsum((zg(L)[1:]**2+zg(L)[:-1]**2)/2*np.diff(L))]; E=np.exp(I[-1]-I); S=np.trapezoid(.5*(1-2*F/r)*(zg(L)**2-zf(L)**2)/E*r,L)
print('balance: excess mass %.9f  excess loss %.9f'%(D0,S)); assert abs(D0-S)<1e-7
# (3) same flux function, extra mass d at r=1: first mu=1 must occur at r>=2d
for d in (1e-2,1e-4,1e-6):
    ev=lambda l,y:np.exp(-l)/2-y[0]; ev.terminal=True
    q=solve_ivp(lambda l,y:[-np.exp(-l)*(1-2*y[0]*np.exp(l))*zf(-l)**2/2],(0,30),[F[-1]+d],events=ev,rtol=1e-11,atol=1e-16,method='DOP853'); rh=np.exp(-q.t_events[0][0]); assert rh>=2*d; print('extra mass %.0e: mu=1 at r=%.3e (bound %.1e)'%(d,rh,2*d))
# (4) x'=s x^3: s=+1 both sides leave, s=-1 attracts; x'=x^2: x<0 attracted
fl=lambda f,x,T=3e3,n=300000:__import__('functools').reduce(lambda y,_:y+T/n*f(y) if abs(y)<1 else y,range(n),x)
print('cubic +:',fl(lambda x:x**3,.05),fl(lambda x:x**3,-.05),' cubic -:',fl(lambda x:-x**3,.05),' quadratic:',fl(lambda x:x*x,.05),fl(lambda x:x*x,-.05))
