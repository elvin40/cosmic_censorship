# Lemma 2(b) of KASNER_SCC.md: minimum over n of the tidal form at b=1 for random sub-critical vacuum exponent sets.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def tidal(p,x):
    n=x/np.linalg.norm(x);D=np.diag(p);q=n@D@n
    P=np.eye(len(p))-np.outer(n,n)
    return np.linalg.norm(P@((1+q)*D-D@D-np.outer(D@n,D@n))@P)
def sub(p): s=np.sort(p);return s[-1]+s[-2]-s[0]
def proj(x): # onto sum p = sum p^2 = 1
    x=x-x.mean();return x/np.linalg.norm(x)*np.sqrt(1-1/len(x))+1/len(x)
for d in (10,11,12):
    best=9.;c=0
    while c<25:
        p=proj(minimize(lambda x:sub(proj(x)),rng.normal(size=d),method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000)).x)
        if sub(p)>=1: continue
        c+=1
        best=min([best]+[tidal(p,np.eye(d)[i]) for i in range(d)]+[minimize(lambda x:tidal(p,x),rng.normal(size=d),method='BFGS').fun for _ in range(12)])
    print(d,'min tidal norm',round(best,4)); assert best>0.1
a=tidal(np.array([-1/3,2/3,2/3]),np.array([1.,0,0]));print('(-1/3,2/3,2/3), n = axis:',a);assert a<1e-12
