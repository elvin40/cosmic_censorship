# NUMERICAL test of Theorem 1: (1/2) s dK/ds - (e^K-1) - S(h0) >= 0, S=(1/2) int_0^1 P0^2/(1-u)^2 du, at s=1 for slopes up to moderate size.
import numpy as np,sys
sys.path.insert(0,'../review_scan')
from dn import run
from onecone import cone
from mixed3 import basis
rng=np.random.default_rng(3)
for N in (401,1601):
    v=np.linspace(0,1,N);rng=np.random.default_rng(3);out=[]
    for kind in ('cos','poly','step'):
        for k in range(12):
            h=rng.standard_normal(8)@basis(kind,8,v);h/=np.abs(np.gradient(h,v)).max()
            for q in (.1,.374,1.,2.):
                f=lambda s:run(v,s*q*h);d=1e-3;a,b,c=f(1-d),f(1),f(1+d)
                if b[0] or c[0]: continue
                K=b[2][-1];kap=(c[2][-1]-a[2][-1])/(2*d);S=cone(v,q*h)[3]/2;K2=cone(v,q*h)[1];out.append((q,(kap/2-np.expm1(K)-S)/K**2,(1-np.exp(-K)-K2-S)/K2**2))
    for q in (.1,.374,1.,2.):
        r=[o for o in out if o[0]==q];print(N,'q',q,'cases',len(r),'min (E)-surplus/K^2 %.4f'%min(o[1] for o in r),'min (W-K2-S)/K2^2 %.4f'%min(o[2] for o in r))
