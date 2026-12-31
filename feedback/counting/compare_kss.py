"""Independent check: kss.py mode function D(sigma) against gam(lam), sigma=lam-1. Claim: D = C(sigma)(sigma+K) gam, C>0 smooth. kss fails at integer kap."""
import sys; sys.path[:0]=['../../k_selfsimilar']; sys.dont_write_bytecode=True
import numpy as np
from kss import Background,D
from scipy.optimize import brentq
from css_count import gam,rates
for K in (.1,.3,1/3,.4,.45,.52,.55,.57613198):
    b=Background(K); sg=np.array([1e-6,.02,.05,.1,.2,.3,.5,1.,2.]); d=D(b,sg).real; ga=np.array([gam(K,s) if s>1e-3 else np.nan for s in sg]); 
    r=rates(K); f=lambda s:D(b,[s])[0].real
    z=[]; S=np.linspace(1e-4,1.5,60); v=D(b,S).real
    for i in range(59):
        if v[i]*v[i+1]<0: z.append(1+brentq(f,S[i],S[i+1],xtol=1e-9))
    print('K %.5f match %.0e D(0) %+.4e rates>1 kss %s, scalar ODE %s | D/((s+K)gam)'%(K,b.match_res,d[0],np.round(z,6),np.round(r,6)),np.round((d/((sg+K)*ga))[1:],4),flush=True)
