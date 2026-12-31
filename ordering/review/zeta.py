"""Bound |zeta| <= (pi/sqrt2)(sqrt(ln kappa)+(2e)^-1/2) on random K2 profiles, zeta=-(1/gb)int gb p; smallest kappa_* with kappa-1>bound^2."""
import numpy as np
from scipy.optimize import brentq
B=lambda k:np.pi/2**.5*(np.sqrt(np.log(k))+(2*np.e)**-.5)
print('kappa_*',(ks:=brentq(lambda k:k-1-B(k)**2,2,100)),'mu_*',1-1/ks)
rng=np.random.default_rng(0);n=20001;x=np.linspace(0,1,n);dx=x[1];ci=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)*dx])
worst=0;w2=0;bad=0
for t in range(4000):
    chi=np.zeros(n)
    for _ in range(rng.integers(1,4)):
        c=rng.random();wd=10**rng.uniform(-2.5,0);chi+=rng.exponential()*np.exp(-((x-c)/wd)**2)/wd
    chi+= rng.random()*x**rng.integers(0,60)
    w=rng.exponential()*rng.integers(0,2)+ci(chi);h=ci(w);h*=10**rng.uniform(-1,1.3)/h[-1]
    hb=np.zeros(n);hb[1:]=ci(h)[1:]/x[1:];p=np.zeros(n);p[1:]=(h-hb)[1:]/x[1:];p[0]=p[1]
    lg=ci(x*p*p)
    if lg[-1]>300: continue
    g=np.exp(lg);gb=np.ones(n);gb[1:]=ci(g)[1:]/x[1:];k=g/gb;i=slice(200,None)
    z=ci(gb*p)/gb;R=(z[i]/B(np.maximum(k[i],1)));worst=max(worst,R.max());assert (np.diff(k)>-1e-9*k[1:]).all()
    m=(k[i]>1)&(z[i]**2>=k[i]-1);w2=max(w2,k[i][m].max() if m.any() else 0)
print('max |zeta|/bound',worst,' largest kappa found with zeta^2>=kappa-1:',w2)
