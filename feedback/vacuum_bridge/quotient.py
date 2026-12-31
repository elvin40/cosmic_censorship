"""Leading amplitude in wave gauge (parallel transport) along null geodesics of Kasner-type metrics:
full norm in the K-invariant frame against the norm modulo gauge p(.)xi. Density factor left out of both."""
import numpy as np
from scipy.integrate import solve_ivp
eta=np.diag([-1.,1,1,1])
def run(p,c,T,rng):
    p=np.array(p,float); c=np.array(c,float)
    mom=lambda t: np.r_[-np.sqrt((c**2*t**(-2*p)).sum()), c*t**(-p)]      # p^a in frame, toward t=0
    P0=mom(1.); k=P0[1:]/np.linalg.norm(P0[1:])
    a=np.linalg.svd(k[None])[2][1:]                                        # screen basis
    m1,m2=np.r_[0,a[0]],np.r_[0,a[1]]
    TT=np.outer(m1,m1)-np.outer(m2,m2)
    xi=rng.normal(size=4); h0=TT+np.outer(P0,xi)/abs(P0[0])+np.outer(xi,P0)/abs(P0[0])  # contravariant, satisfies p.h=1/2 p tr h
    def f(L,V):                                                            # columns of a parallel frame, L=log t
        t=np.exp(L); q=mom(t); V=V.reshape(4,4); d=np.zeros((4,4))
        d[0]=-(p*q[1:])@V[1:]; d[1:]=-(p*q[1:])[:,None]*V[0]
        return (d/q[0]).ravel()                                            # dL/dlam = p^0/t
    s=solve_ivp(f,[0,-T],np.eye(4).ravel(),rtol=1e-11,atol=1e-13,method='DOP853')
    F=s.y[:,-1].reshape(4,4); P1=mom(np.exp(-T)); assert np.allclose(F@P0,P1,rtol=1e-6)
    H=F@h0@F.T
    def q(h,P):
        n=P/abs(P[0]); A=np.stack([(np.outer(n,e)+np.outer(e,n)).ravel() for e in np.eye(4)],1)
        return np.linalg.norm(h.ravel()-A@np.linalg.lstsq(A,h.ravel(),rcond=None)[0])
    cons=np.linalg.norm(H@eta@P1-.5*P1*np.trace(H@eta))/np.linalg.norm(H)/np.linalg.norm(P1)
    return np.log(np.linalg.norm(H)/np.linalg.norm(h0))/T, np.log(q(H,P1)/q(h0,P0))/T, cons
rng=np.random.default_rng(1)
u=2;D=1+u+u*u
for name,p in (('(-1,2,2)/3',(-1/3,2/3,2/3)),('u=2',(-u/D,(1+u)/D,u*(1+u)/D)),('scalar (7,1,1)/9',(7/9,1/9,1/9))):
    for c in ((0,0,1),(1,0,0),(1,1,1),(.3,.5,1e-3)):
        r=run(p,c,12,rng); print(f'{name:18s} c={c} full rate {r[0]:+.4f}  rate modulo gauge {r[1]:+.4f}  constraint {r[2]:.0e}  2max|p|={2*max(map(abs,p)):.4f}')
