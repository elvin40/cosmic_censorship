# checks for SHEAR.md: (1) angular minimum of rough l=2 shear noise, (2) exponent conditions of Section 5
import numpy as np
from math import factorial as F, sqrt, pi
rng=np.random.default_rng(1)
# spin-2 harmonics l=2 in closed form, up to sign
def Y(th,ph):
    c,s=np.cos(th/2),np.sin(th/2); k=sqrt(5/(4*pi))
    r=[k*c**4, 2*k*c**3*s, sqrt(6)*k*c*c*s*s, 2*k*c*s**3, k*s**4]
    return np.array([r[i]*np.exp(1j*(i-2)*ph) for i in range(5)])
n=60; th=np.arccos(np.linspace(-1,1,n)); ph=np.linspace(0,2*pi,2*n,endpoint=False)
TH,PH=np.meshgrid(th,ph,indexing='ij'); B=Y(TH.ravel(),PH.ravel())
assert np.allclose((abs(B)**2).sum(0),5/(4*pi))      # addition theorem: the 10 real fields span every fibre evenly
def noise(p,N=300):
    dB=(rng.normal(size=(5,N))+1j*rng.normal(size=(5,N)))/sqrt(N)
    j=np.arange(N); K=np.tril((np.abs(np.subtract.outer(j,j))+.5)/N,0)
    K=np.where(np.tri(N)>0,K**(p-.5),0); return dB@K.T
for p in (.25,.6,.95):
    r=[];one=[]
    for _ in range(300):
        W=noise(p); G=W@W.conj().T/W.shape[1]         # Gram matrix in v
        q=np.einsum('ia,ij,ja->a',B,G,B.conj()).real; r.append(q.min()/q.max())
        e=abs(W[:,-1]@B)**2; one.append(e.min()/e.max())
    print(f"p={p}: min/max over angles of v-averaged |W|^2: 1%,50% quantile {np.quantile(r,.01):.4f} {np.median(r):.3f}; at one v: median {np.median(one):.1e}")
# exponent conditions: A(t)=max(-s,-kt); (a) -1+t+A<0, (b) -1+t+2A<-s on [0,tau], (c) k tau>s ; one leg: amplitude 1 and factor omega0/omega1
def multi(k,s):
    tau=s/k*(1+1e-6); t=np.linspace(0,tau,4001); A=np.maximum(-s,-k*t)
    return (-1+t+A).max()<0 and (-1+t+2*A).max()<-s
def one(k,s):
    tau=s/k*(1+1e-6); return -1+tau*(1+k)<0 and -1+tau<-s
for k in (.1,.2,.386145,.5,.661013,.767682,.9):
    g=np.arange(1e-3,1.5,1e-3)
    sm=max(s for s in g if multi(k,s)); so=max(s for s in g if one(k,s))
    assert abs(sm-min(1,k/(1-k)))<3e-3 and abs(so-k/(1+k))<3e-3
    print(f"kappa={k}: sup s, many legs {sm:.3f} (min(1,e)={min(1,k/(1-k)):.3f}); one leg {so:.3f} (k/(1+k)={k/(1+k):.3f})")
