"""Adversarial search for <h,S>_Q <= 0 over profiles h (no projection). Ratio normalized by sup theta^2, so it does not depend on scale for small h."""
from blocks import *; from scipy.optimize import minimize
rs_=np.random.default_rng(5)
def val(c,M,amp):
    o=Ops(M); F=qfac(o) if M not in C_ else C_[M]; C_[M]=F; h=np.polynomial.chebyshev.chebval(2*o.x-1,np.r_[0,c]); h=h*amp/np.ptp(h); T,Mm,S,f=ops(o,h); a,b=F@h,F@S; return (a@b)/(a@a)/np.max(f['th']**2),h
C_={}
for amp in (.05,1.,3.):
    best=(9,None)
    for t in range(12):
        c0=rs_.normal(size=10)*np.exp(-.3*np.arange(10)); r=minimize(lambda c:val(c,48,amp)[0],c0,method='BFGS',options=dict(maxiter=150)); 
        if r.fun<best[0]: best=(r.fun,r.x)
    print('range of h %.2f: smallest normalized ratio %.5f (48 nodes) %.5f (96 nodes)'%(amp,best[0],val(best[1],96,amp)[0]),flush=True)
