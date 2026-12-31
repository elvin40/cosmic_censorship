import numpy as np
from kernel import *; from boxes import M2
rng=np.random.default_rng(2)
for d in 10.**-np.arange(1,5):
    v=[]
    for _ in range(4000):
        x=rng.normal(size=3); x/=np.linalg.norm(x); a,b=rng.uniform(0,np.pi,2)
        p,A=wave(1,.8,0,1,a); q,B=wave(np.exp(d*x[0]),.8*np.exp(d*x[1]),d*x[2],-1,b); v.append(abs(M2(p,A,q,B)))
    print("dist",d,"median*d^2",np.median(v)*d*d,"median*d^3",np.median(v)*d**3,"95%*d^2",np.quantile(v,.95)*d*d)
