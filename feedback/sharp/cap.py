"""Threshold of the inequality R-Lap R+|grad R|^2/R < M/2, R>=b=1, for M=A^2 on a cap of angular radius eps (area 4 pi/n), 0 outside. Axisymmetric optimum: Lap w=1 outside (w=log R, w=0 at the antipode), equality inside.
Printed: A_c^2/(2n^2) (uniform mean of rotated amplitudes A/n is above threshold if this is >1), proved lower bound (n-1)^2(3n-1)/(2n^3)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def bd(eps,lam):  # inside: w''+cot w'=1-lam e^{-w}; scale so that w(0)=0 there; returns w,w' at eps
    s=solve_ivp(lambda t,y:[y[1],1-lam*np.exp(-y[0])-y[1]/np.tan(t)],(1e-6,eps),[0,(1-lam)*5e-7],rtol=1e-11,atol=1e-12);return s.y[:,-1]
for n in (2,3,4,5,6,7,10,20,50,200,1000):
    eps=np.arccos(1-2/n);t=1/np.tan(eps/2)                       # -w'(eps)=cot(eps/2) needed
    f=lambda l:bd(eps,l)[1]+t
    hi=2.
    while f(hi)>0 and hi<1e12: hi*=1.3
    l=brentq(f,1,hi,xtol=1e-12);w=bd(eps,l)[0]; # e^{w0}=n e^{-w}, lam=A^2/2 e^{-w0}
    A2=2*l*n*np.exp(-w);print(n,'eps %.4f'%eps,'A_c^2/(2 n^2) = %.5f'%(A2/2/n**2),'bound %.5f'%((n-1)**2*(3*n-1)/(2*n**3)))
