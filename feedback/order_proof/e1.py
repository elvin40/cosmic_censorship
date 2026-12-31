"""Integrated quartic form: E1(f,h)=lim (e^{-K}D_{sh}(f)-D_0(f))/s^2. Alternating minimization of E1/(D0(f)D0(h)) at label (Y,V=1). Polynomial/log-type basis, including slow profiles near the last ray."""
import sys;from two import *
from multiprocessing import get_context
def bas(v,kind,n):
    if kind=='cos': return np.array([np.cos(np.pi*q*v) for q in range(1,n+1)])
    d=1-v+1e-3
    if kind=='log': c=np.linspace(np.log(1e-3),0,n);return np.array([1/(1+np.exp(-(np.log(d)-a)/.45)) for a in c])
    if kind=='cen': c=np.linspace(np.log(3e-2),0,n);return np.array([1/(1+np.exp(-(np.log(v+1e-2)-a)/.3)) for a in c])
def job(z):
    kind,N,seed,yf=z;v=np.linspace(0,1,N) if kind=='cos' else (dn.grid(1.,N,1.,3e-3,.6) if kind=='log' else dn.grid(1.,N,0.,3e-2,.6))
    n=12;F=bas(v,kind,n);V=N-1;Y=min(int(np.searchsorted(v,yf)),V);_,_,k0=resp(v,0*v,F);B=mat(k0[:,Y,V],n);s,Q=np.linalg.eigh(B);ok=s>1e-7*s[-1];Q=Q[:,ok]/np.sqrt(s[ok])
    g=np.random.default_rng(seed);c=Q@g.normal(size=Q.shape[1]);last=None
    for it in range(40):
        c=c/np.sqrt(c@B@c);h=c@F;q=[]
        e=3e-2;_,K,k=resp(v,e*h,F);_,K2,kb=resp(v,e/2*h,F);M=lambda K,k,e:(np.exp(-K[Y,V])*mat(k[:,Y,V],n)-B)/e**2
        E=(4*M(K2,kb,e/2)-M(K,k,e))/3;w,U=np.linalg.eigh(Q.T@E@Q);c=Q@U[:,0]
        if last and abs(last-w[0])<1e-6: break
        last=w[0]
    return z,float(w[0]),it
if __name__=='__main__':
    J=[(k,N,s,y) for k in ('cos','log','cen') for y in (.1,.5,1.) for N in (151,301) for s in (0,1)]
    with get_context('fork').Pool(8) as p:
        for r in p.imap(job,J): print(*r,flush=True)
