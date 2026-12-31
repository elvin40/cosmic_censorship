"""First cone: E = e^{-alpha}(f_v(rho_v)-f_t(rho_v)), rho_v=1, extremal gamma, c2. Finds the smallest a=alpha+delta with min E<0."""
import numpy as np
from scipy.optimize import minimize
def E(a,d,s):
    al=a-d;b=-np.expm1(-a);be=b-s
    return np.expm1(d)*be**2/(2*al)+np.exp(d)*(s*s/(2*d)+b*b-b+.5)-(be*be-be+.5)
def mn(a): return min((lambda r:(r.fun,*r.x))(minimize(lambda z:E(a,z[0]**2,z[1]),[d0,s0],method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-15,maxiter=4000))) for d0 in (.4,.6,.9) for s0 in (-.6,-.2))
if __name__=='__main__':
    for a in (3,6,10,12,13,14,15,16,20,30,60): r=mn(a);print(a,r[0],'delta',r[1]**2,'s',r[2])
