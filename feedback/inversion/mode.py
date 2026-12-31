# growing mode h = tau^{-1} k on the smooth cones: k = Hess f - f h ~ x^3 = e^{-3r}  (rate D-3 = 3, i.e. 3/2 per -log(-u))
import numpy as np
from scipy.integrate import solve_ivp
from filling import rhs,kw
def F(r,y):
    d=rhs(r,y[:4]); a,b,p,q,f,g=y
    return d+[g,5*f-2*(p/a+q/b)*g]
for b0 in (0.465664425397388,0.0802024112956087,0.015743637822215734,0.0031077064199312183,0.018892365):
    r=1e-3*min(b0,1); b2=(4*b0+1/b0)/3; a3=(2-b2/b0)/6
    y=[r+a3*r**3,b0+b2*r*r/2,1+3*a3*r*r,b2*r,1+5*r*r/6,5*r/3]
    s=solve_ivp(F,(r,3.5),y,t_eval=[2,2.5,3,3.5],**kw)
    print(b0,'S^2 part of k, times e^{3r}/f(center):',[(q*g/b-f)*np.exp(3*t)  for t,(a,b,p,q,f,g) in zip(s.t,s.y.T)])
