"""exact q'(0) for polynomials phi_v=sum_j a_j (1-v)^(n_j) on [0,1]; and the closed form for powers phi_v=v^(delta-1)"""
from chk_qprime import *
from math import comb
import numpy as np
from qprime import J
from scipy.optimize import minimize
def poly(ns,a):
    co=[fmpq(0)]*(max(ns)+1)
    for n,x in zip(ns,a):
        for k in range(n+1): co[k]+=fmpq(x)*comb(n,k)*(-1)**k
    return co
for D in (4,7):
  for ns in ((0,2,8),(0,4,16),(0,3,8,24),(0,3,9,40),(0,3,12,60),(0,3,9,30,100)):
    t=np.linspace(-11,0,1201);t=(t[1:]+t[:-1])/2;v=np.exp(t);F=np.array([v*(1-v)**n for n in ns])
    f=lambda a:J(a@F,t,float(D),0);best=min((minimize(f,np.array(ns)**.65*np.exp(.3*np.random.default_rng(k).normal(size=len(ns)))+.5,method='Nelder-Mead',options=dict(maxfev=600)) for k in range(4)),key=lambda r:r.fun)
    a=best.x/best.x[0];ai=[int(round(z*100)) for z in a];q=closed(poly(ns,ai),D);print(D,ns,'min J',round(best.fun,4),'int coeffs',ai,'EXACT sign of q\'(0):',(q>0)-(q<0),float(q),flush=True)
