"""40-digit evaluation of residual.py for large nu/mu (same code, mpmath objects)."""
import numpy as np,mpmath as mp,sys
sys.argv=['x','1','0']
import kernel as K,boxes as B
mp.mp.dps=50
class NP:            # numpy with mp trig and object zeros
    def __getattr__(s,n): return getattr(np,n)
    cos=staticmethod(mp.cos);sin=staticmethod(mp.sin);sqrt=staticmethod(mp.sqrt)
    zeros=staticmethod(lambda sh,*a:np.full(sh,mp.mpc(0),dtype=object))
K.np=NP();B.np=NP()
O=lambda M:np.vectorize(mp.mpf,otypes=[object])(M)
K.eta=B.eta=O(K.eta);K.L=B.L=O(K.L)
def wave(pp,pm,phi,sgn=1,pol=0):
    rho=(pp+pm)/2;u=(pp-pm)/(pp+pm);s=2*mp.sqrt(pp*pm)/(pp+pm);c,S=mp.cos(phi),mp.sin(phi)
    et=np.array([mp.mpf(0),u*c,u*S,-s],object);ep=np.array([mp.mpf(0),-S,c,mp.mpf(0)],object)
    A=mp.cos(2*pol)*(np.outer(et,et)-np.outer(ep,ep))+mp.sin(2*pol)*(np.outer(et,ep)+np.outer(ep,et))
    return np.array([-sgn*rho,sgn*rho*s*c,sgn*rho*s*S,sgn*rho*u],object),A
import re
src=open('residual.py').read().split('rng=')[0].replace('from kernel import *','').replace('from boxes import M,f1,temporal','').replace('0.5','HALF')
ns=dict(HALF=mp.mpf('.5'),dx=K.dx,h2=K.h2,M=B.M,f1=B.f1,temporal=B.temporal,eta=K.eta,L=K.L);exec(src,ns);ns['np']=np
rng=np.random.default_rng(5)
if __name__=="__main__":
  for e in (2,4,6,8,10,12):
    v=[]
    for _ in range(1500):
        r=mp.mpf(10)**e;D=mp.mpf(10)**rng.uniform(-3,3);P1,D1=2/(1+D),2*D/(1+D);t=mp.mpf(10)**rng.uniform(-1.5*e-1,1);P2,D2=2*r/(1+t),2*r*t/(1+t)
        p,A=wave(P1,D1,mp.mpf(0),1,mp.mpf(rng.uniform(0,np.pi)));q,Bq=wave(P2,D2,mp.mpf(rng.uniform(0,2*np.pi)),int(rng.choice([1,-1])),mp.mpf(rng.uniform(0,np.pi)))
        w=mp.sqrt(P1*D1*P2*D2)/r
        v.append((float(abs(ns['res'](p,A,q,Bq))*w*min(1,abs((p+q)@K.L)/(D1+D2))),float(D1/D2),float(D1),float(P1)))
    v.sort(reverse=True);print("nu/mu 1e%d max %.3e 99%% %.3e  at D1/D2,D1,P1:"%(e,v[0][0],v[15][0]),v[0][1:],flush=True)
