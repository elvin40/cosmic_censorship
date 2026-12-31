"""Resonant coefficient C(kappa,phi) at D1=D2 (pair p1, -p2): full vacuum and model without h2."""
import numpy as np
from kernel import *
def C(p1,p2,phi,D=1.,pol1=0,pol2=0):
    p,A=wave(p1,D,0.,1,pol1); q,B=wave(p2,D,phi,-1,pol2); return parts(p,A,q,B)
def avg(p1,p2,D=1.,n=4096):
    return np.mean([C(p1,p2,2*np.pi*(j+.5)/n,D) for j in range(n)],axis=0)
rng=np.random.default_rng(0)
print("boost invariance: C(p+/l,l D)/l"); 
for l in [1,3,.2]: print(l,C(7/l,40/l,.8,l,.3,.9)/l)
print("kappa, phi: vacuum total | model (no h2)")
for k in [1.001,1.1,2,10,100,1e4,1e6]:
    print(k,[ (complex(np.round(C(1,k,f,1,.2,.5).sum(),6)),complex(np.round(C(1,k,f,1,.2,.5)[1:].sum(),6))) for f in [0.01,.5,2,3.1]])
print("azimuthal average, polarized"); 
for k in [1.05,1.5,4,16,64,1024,65536]:
    a=avg(1,k); print(k,"vac",a.sum(),"model",a[1:].sum())
