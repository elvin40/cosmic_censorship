"""Referee tests of WHY_GROWTH Theorem 1.
(1) Explicit nonlinear family: collapsing scalar-field (stiff) FRW with curvature k, every member singular, vertex chi=s=0, past cone chi=s.
    Label c = area radius on the data cone s+chi=1. Checks int M dk + int d_c m dV = [G] and the decay of M.
(2) Self-similar k-family: M = r d/dk[k^2/(2(1+k^2))], loss = 1+k^2.
(3) Abstract family that satisfies every relation used in the proof of Theorem 1 except bounded variation of V, with M >= 3/4."""
import mpmath as mp, numpy as np
mp.mp.dps=40
T=lambda k,s: 2*s if k==0 else mp.re(mp.sin(2*mp.sqrt(k)*s)/mp.sqrt(k))
S=lambda k,x: x if k==0 else mp.re(mp.sin(mp.sqrt(k)*x)/mp.sqrt(k))
R=lambda k,s,x: mp.sqrt(T(k,s))*S(k,x)
V=lambda k: R(k,mp.mpf(1)/2,mp.mpf(1)/2)
def m(k,c,r):
    e=mp.findroot(lambda e:R(k,(1-e)/2,(1+e)/2)-c,0) if c!=V(k) else mp.mpf(0)
    s=mp.findroot(lambda l:mp.log(R(k,mp.exp(l),mp.exp(l)+e)/r),mp.log(r/mp.sqrt(2))*2/3); s=mp.exp(s)
    return r*S(k,s+e)**2/(2*T(k,s)**2)
def parts(k,r):
    d=mp.mpf(10)**-9*r; v=V(k)
    return (m(k+d,v,r)-m(k-d,v,r))/(2*d),(m(k,v+d,r)-m(k,v-d,r))/(2*d)
a,b=mp.mpf(-1)/2,mp.mpf(1)/2
x,w=np.polynomial.legendre.leggauss(10)
print('(1) curved FRW family, k in [-1/2,1/2]')
for r in ('1e-1','1e-2','1e-3','1e-4'):
    r=mp.mpf(r); I1=I2=mp.mpf(0); Ms=[]
    for xi,wi in zip(x,w):
        k=mp.mpf(xi)/2; M,mc=parts(k,r); dV=mp.diff(V,k); I1+=wi*M/2; I2+=wi*mc*dV/2; Ms.append(M)
    G=m(b,V(b),r)-m(a,V(a),r); assert abs(I1+I2-G)<1e-9*abs(I2)
    print('r %s  int M dk %+.5e  int d_c m dV %+.5e  sum %+.3e  [G] %+.3e  M/r^(1/3) in %.4f..%.4f'%(mp.nstr(r,2),I1,I2,I1+I2,G,min(Ms)/r**(mp.mpf(1)/3),max(Ms)/r**(mp.mpf(1)/3)))
print('(2) k-family: loss 2 zeta dzeta/dlog(1+a) with zeta=k, a=k^2; expected 1+kappa-0')
for k in (.2,3**-.5,.9): print('  k^2=%.3f loss %.6f expected %.6f'%(k*k,2*k/(2*k/(1+k*k)),1+k*k))
print('(3) abstract family, kappa=1/3, V = sum N_j^-alpha sin(N_j p), alpha=0.8, N_j=16^j')
al,q,J=.8,16,5; p=np.linspace(0,2*np.pi,2**21+1); N=[float(q**j) for j in range(1,J+1)]
for k in range(1,4):
    Nk=N[k-1]; r=Nk**(-3*(1-al)); bb=-2*Nk**(al-1)*np.cos(Nk*p); db=2*Nk**al*np.sin(Nk*p)
    dVk=sum(n**(1-al)*np.cos(n*p) for n in N[:k]); rest=sum(n**-al*np.sin(n*p) for n in N[k:])
    M=1+db*rest; y=bb*dVk; G=p+np.r_[0,np.cumsum((y[1:]+y[:-1])/2)]*(p[1]-p[0])+bb*rest
    print('  N %6d r %.2e: M in %.3f..%.3f  sup|d_c m|/r^(1/3) %.2f  sup|G|/r %.3f  (need <= 1/4)  TV of V up to this scale %.1f'%(Nk,r,M.min(),M.max(),abs(bb).max()/r**(1/3),abs(G).max()/r,np.abs(dVk).sum()*(p[1]-p[0])))
