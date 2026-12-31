"""Closed trapped sections in the drift-admissible exteriors P=1/(sin^2+d), lam=first eigenvalue: search over f=c1 y^2+c2 y^4."""
import warnings; warnings.filterwarnings('ignore')
import sys; sys.path.insert(0,'../cone_hidden')
import numpy as np, ext, json
from scipy.optimize import minimize
cases={'inf':(1.726079429,None),'3':(6.72946,3),'1':(3.2662188310667233,1),'0.3':(2.04139215279622,.3)}
def score(c,l,P,n,full=False):
    try: o=ext.run(l,P=P,c=tuple(c),n=n,r1=1e3)
    except Exception: return 9.
    M=np.max(o['TH']*(1+o['r'][:,None]/2),axis=1); i=np.nanargmin(M)
    return (M[i],o['kind'],float(o['r'][i]),o['res'],o['rend']) if full else float(M[i])
rng=np.random.default_rng(1)
for k in (sys.argv[1:] if __name__=="__main__" else []):
    l,d=cases[k]; P=(lambda y:1+0*y) if d is None else (lambda y,d=d:1/(1-y*y+d)); best=(9,None)
    for j in range(36):
        c=rng.uniform([-.7,-.4],[-.2,.3]); v=score(c,l,P,16)
        if v<best[0]: best=(v,c)
    s=minimize(score,best[1],args=(l,P,16),method='Nelder-Mead',options=dict(maxfev=50,xatol=1e-3,fatol=1e-3))
    print('d',k,'best c',s.x,'n16 max theta(1+r/2)',s.fun,flush=True)
    for n in(24,32,40): print('    n',n,score(s.x,l,P,n,True),flush=True)
