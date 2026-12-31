"""Degree-0 self-similar linear fields on Minkowski, F=rf(x), x=r/(-u): (1-2x)F''=l(l+1)F/x^2, F~x^(l+1). F'' ~ log-divergent F at x=1/2:
prints F(1/2) (must be nonzero) and the coefficient of (1-2x)log(1-2x), expected l(l+1)F(1/2)."""
import numpy as np
from scipy.integrate import solve_ivp
for l in range(1,11):
    L=l*(l+1);x0=1e-2;c=[1.]
    for m in range(1,40): c.append(c[-1]*2*(l+m)*(l+m-1)/((l+1+m)*(l+m)-L))     # series of F at the center
    F0=sum(a*x0**(l+1+m) for m,a in enumerate(c));G0=sum((l+1+m)*a*x0**(l+m) for m,a in enumerate(c))
    s=solve_ivp(lambda x,y:[y[1],L*y[0]/x**2/(1-2*x)],(x0,.5-1e-9),[F0/F0,G0/F0],rtol=1e-11,atol=1e-14,dense_output=True,method='LSODA')
    d=1e-4;D=lambda d:s.sol(.5-d)[1];F=s.y[0,-1];slope=(D(1e-8)-D(1e-6))/np.log(100)/F
    print(l,'F(1/2)>0:',F>0,'F\' log slope / F(1/2) = %.4f, expected %.4f'%(slope,2*L))
