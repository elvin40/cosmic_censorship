# Kasner (-1/3,2/3,2/3): numeric Stokes check  int_{K_1} |R|^2 d^3x = 4 |flux of tau_2 through boundary|  (t=1 slice)
# tau_2 = R_{abcd} *F^{cd}; on t=1 its spatial components give a vector field V^i=eps^{ijk}tau_jk/2; div V = |R|^2/4 (up to sign, not enough alone:
# the slice condition also uses K^t=1). Volume of K_1 from the support function.
import numpy as np
from scipy.integrate import quad
E=lambda c1,cp: quad(lambda u:3*np.sqrt(cp**2*1+c1**2*u**6),0,1,epsabs=1e-13)[0]   # s=u^3, int s^{-2/3}(cp^2+c1^2 s^2)^{1/2}ds
# boundary by gradient: x1=dE/dc1, xp=dE/dcp
x1=lambda a: quad(lambda u:3*np.cos(a)*u**6/np.sqrt(np.sin(a)**2+np.cos(a)**2*u**6),0,1,epsabs=1e-12,limit=300)[0]
xp=lambda a: quad(lambda u:3*np.sin(a)/np.sqrt(np.sin(a)**2+np.cos(a)**2*u**6),0,1,epsabs=1e-12,limit=300)[0]
s=np.linspace(0,1,4001); a=np.pi/2*(s**3); a[0]=1e-15
X=np.array([x1(q) for q in a]); P=np.array([xp(q) for q in a]); X[0]=.75;P[0]=0
vol=2*np.trapezoid(np.pi*P**2,-X) if hasattr(np,'trapezoid') else 0
# electric Riemann at t=1: E_ii=p_i(1-p_i) type; *F spatial from F_{0i}=p_i(1-p_i)x_i ; tau_2 spatial 2-form dual vector V_i = 2*lam_i*F_0i with lam=R_{jkjk}=p_j p_k
p=np.array([-1/3,2/3,2/3]); lam=np.array([p[1]*p[2],p[0]*p[2],p[0]*p[1]]); div=2*np.sum(lam*p*(1-p))
print('volume of past at t=1:',vol,' int |R|^2 =',64/27*vol,' div V =',div,' |R|^2/4 =',16/27, '(sign = orientation)')
