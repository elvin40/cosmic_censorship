"""Log-length of {a>1/2} and {a>.9} inside C for self-similar interiors, K->1; Theorem A on time-dependent static-core data is in checks.py.
Also: transition solution between the two plateau states (r=e^{-xi}cosh(2kq)^{1/2}, k=1/sqrt3): stretch of neighboring rays."""
import numpy as np
from scipy.integrate import solve_ivp, quad
for eps in (1e-2,1e-3,1e-4,1e-6,1e-8):
    k=np.sqrt(1-eps)
    def g(s,q):
        t,a,lG=q; x=np.exp(s); h=np.exp(lG)/2
        return [h*(a*t+t-x*(k+t)/h)/(x-h),(1+a)*(t*t-a),a]
    ev=lambda s,q:q[2]-np.log(2)-s-1e-9; ev.terminal=True
    x0=1e-5; o=solve_ivp(g,(np.log(x0),200),[k*x0,(k*x0)**2/3,0.],rtol=1e-11,atol=1e-14,events=ev,max_step=.02,method='LSODA')
    s,a=o.t,o.y[1]; L=lambda c:s[-1]-s[a>c][0] if (a>c).any() else 0
    print('1-K=%.0e a_C=%.6f length{a>1/2}=%.3f length{a>.9}=%.3f  max a=%.4f'%(eps,a[-1],L(.5),L(.9),a.max()))
k=1/np.sqrt(3); z=lambda q:np.tanh(2*k*q)   # r_q/r=k z, r_xi=-r ; ds2=r^2[(9/... )(-dq2+dxi2)+dO2], g(dr,dr)=(1-k^2 z^2)/c, c=N^2/(N^2-1)=4/3
a=lambda q:(1-.75*(1-z(q)**2/3))/(.75*(1-z(q)**2/3))
# ingoing ray q-xi=const: dt=-dr/r=(1-k z)dq ; along outgoing cone q+xi=const: dlog r=(1+k z)dq
print('a at ends %.4f middle %.4f; int(1-a)dt on a ray = %.6f, log(2+sqrt3)=%.6f'%(a(20),a(0),quad(lambda q:(1-a(q))*(1-k*z(q)),-15,15)[0],np.log(2+np.sqrt(3))))
