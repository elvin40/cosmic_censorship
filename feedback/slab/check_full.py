"""Checks for SLAB_FULL.md.
1. Boost-weight bookkeeping: every term of the Dafermos-Luk equations (3.2)-(3.6), written in the
   weighted unknowns, has coefficient Omega^0 (zero order) or Omega^1 (angular derivative).
2. Schwarzschild interior: exact check of the weighted equations for trX, om-bar, varpi, R.
3. The iterated integral in Step 3 of Theorem A is bounded uniformly in the length s."""
import sympy as sp, numpy as np
from itertools import product
# weight w(phi): weighted unknown = Omega^w phi ; e3-equation multiplied by Omega^w, e4-equation by Omega^(w+2)
w=dict(chi=2,chib=0,eta=1,etab=1,omb=0,al=4,be=3,rho=2,sig=2,beb=1,alb=0)
E3={ # d_u equations: lhs: list of terms; 'D' marks an angular derivative
 'chib':['chib chib','omb chib','alb'],'etab':['chib etab','chib eta','beb'],
 'al':['chib al','omb al','D be','chi rho','chi sig','eta be'],'be':['chib be','omb be','D rho','D sig','chi beb','eta rho','eta sig'],
 'rho':['chib rho','D beb','chi alb','eta beb'],'sig':['chib sig','D beb','chi alb','eta beb'],
 'beb':['chib beb','omb beb','D alb','eta alb']}
E4={'chi':['chi chi','al'],'eta':['chi eta','chi etab','be'],'omb':['eta eta','eta etab','rho'],
 'be':['chi be','D al','eta al','etab al'],'rho':['chi rho','D be','chib al','eta be','etab be'],'sig':['chi sig','D be','chib al','eta be','etab be'],
 'beb':['chi beb','D rho','D sig','chib be','etab rho','etab sig'],'alb':['chi alb','D beb','chib rho','chib sig','eta beb','etab beb']}
for eqs,shift in((E3,0),(E4,2)):
    for l,ts in eqs.items():
        for t in ts:
            f=t.split(); D='D' in f; c=w[l]+shift-sum(w[x] for x in f if x!='D')
            assert c==(1 if D else 0),(l,t,c)
print("1. all terms: coefficient Omega^0, or Omega^1 with an angular derivative: OK")
r,M=sp.symbols('r M',positive=True); f=1-2*M/r; O2=-f; d=lambda F:sp.diff(F,r)*f   # d_u r = d_v r = f
ch=O2; # Omega^2
trX=2*f/r; trchb=2*f/r; phi=sp.log(O2)/2; omb=-d(phi); varpi=d(phi); rho=-2*M/r**3; K=1/r**2; R=O2*rho; z=sp.simplify
assert z(d(trX)+trchb*trX+2*O2*K)==0            # d_u trX
assert z(d(omb)-R)==0                           # L omb
assert z(d(varpi)+R)==0                         # d_u varpi = -L omb
assert z(d(R)-(2*varpi*R-sp.Rational(3,2)*trX*R))==0   # L R
assert z(d(R)-(-2*omb*R-sp.Rational(3,2)*trchb*R))==0  # d_u R
assert z(d(trX)-(2*varpi*trX-trX**2/2))==0      # L trX (Raychaudhuri)
assert z(R-(-O2*K-trX*trchb/4))==0              # Gauss
print("2. Schwarzschild interior: OK")
def it(kap,lam,N,s,n=4000):   # I_N(s)=int e^{-kap x1}..e^{-kap xN} e^{lam xN}, 0<xN<..<x1<s
    x=np.linspace(0,s,n); h=x[1]-x[0]; F=np.exp(lam*x)
    for _ in range(N):
        g=np.exp(-kap*x)*F; F=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*h)])
    return F[-1]
for N in(1,2,3,4,5,6): print("3. kappa=1, growth rate 3.5, N=%d: I_N(10),I_N(20),I_N(40) = %.3g %.3g %.3g"%((N,)+tuple(it(1,3.5,N,s) for s in(10,20,40))))
