"""Numerical check of the hand estimates in ONECONE.md Section 5 on random profiles: each printed ratio must be <=1 (or >=0 where stated)."""
import numpy as np,jax.numpy as jnp
from core import *
rng=np.random.default_rng(5);t=np.geomspace(1e-9,1e6,60000);W={}
def upd(k,v,f): W[k]=f(W.get(k,v),v)
for k in range(400):
    x=np.log10(t);y=np.zeros_like(t)
    for _ in range(rng.integers(1,7)): y+=rng.standard_normal()*10**rng.uniform(-1,1)*np.exp(-((x-rng.uniform(-5,3))/10**rng.uniform(-1.3,.6))**2)*np.cos(rng.uniform(0,8)*x)
    ga=y/(1+t)**2*(10**rng.uniform(-2,1.5)) if k%2 else y/t/(1+1/t**1.5)
    q=allq(jnp.array(t),jnp.array(ga));T=t[-1];Jl=float(q['J'][-1])
    J,N,S1,S2,U,B,e,n,Pp,P=[np.array(q[a]) for a in('J','N','S1','S2','U','B','e','n','Pp','P')];E,E2,kap,A=[float(q[a]) for a in('E','E2','kap','A')];b=B/t**2
    K=np.array(KK(q));I=lambda f:float(tr(jnp.array(f),jnp.array(t)))
    scale=np.max(np.abs(K));upd('min (KK-(J2-N/s+S2/s))/max|KK|',np.min(K-(J*J-N/t+S2/t))/scale,min)
    qq=S2/t;th=1/3;upd('max (N/s-J2-S2/s)/(kap/th+th J2)',np.max((N/t-J*J-qq)/(kap/th+th*J*J)),max)
    upd('int P1 J2/(9 kap E)',I(Pp*J*J)/(9*kap*E),max);upd('int P1(kap-KK)+/(7 kap E)',I(Pp*np.maximum(kap-K,0))/(7*kap*E),max)
    upd('P(1+1/d)/A',np.max(P*(1+1/t))/A,max);upd('E2/(kap E)',E2/kap/E,max)
    c=lambda f,k: np.array(cum(jnp.array(f),jnp.array(t)))+f[0]*t[0]/(k+1)
    ce=c(e,0);Qe=(1+t)**2*Pp*ce+c(e*(1+t)**2*ga**2,0)-U**2*ce-2*U*c(e*J,1)-c(e*J*J,2);d=.5
    lb=-(.5+d)*E*J*J/t-(1+1/d)*c(e*J*J,2);upd('min (Qe-lb)/scale',np.min((Qe-lb))/np.max(np.abs(Qe)),min)
    upd('int P/d3 J2 /(4AE)',I(P*J*J/t**3)/(4*A*E),max);upd('int P/d2 int eJ2/(E^2 kap)',I(P/t**2*c(e*J*J,2))/(E*E*kap),max)
for k,v in W.items(): print('%-40s %.4g'%(k,v))
