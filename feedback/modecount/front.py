"""Transmission factor g of one exact transition for the gauge-invariant perturbation of mu, wave exp(pV+qU), pq=3/4.
rate-kappa part from (4.8); delta mu = D*(al+be*D'/D) from the two linearized constraints of ladder/sym3.py"""
import sympy as sp
z,k,U,U1,L,L1,D,D1=sp.symbols('z k U U1 L L1 D D1'); s3=sp.sqrt(3); R=sp.Rational
uq,ux,pq,px=z/s3,-1,z,-1/s3; P,P1=s3*U,s3*U1; W,W1=U+L,U1+L1      # gauge B=B'=0, then D=L, D'=L'
U2=k**2*U-4*(uq*U1-ux*k*U)-R(8,3)*L
C1=U2+k**2*U+2*uq*U1+2*ux*k*U-2*(uq*W1+uq*U1+ux*k*W+ux*k*U)+2*(pq*P1+px*k*P)
C2=k*U1+uq*k*U+ux*U1-(uq*k*U+ux*W1)-(uq*k*W+ux*U1)+pq*k*P+px*P1
so=sp.solve([sp.expand(C1.subs({L:D,L1:D1})),sp.expand(C2.subs({L:D,L1:D1}))],[U,U1],dict=True)[0]
dm=sp.simplify(R(3,2)*(uq*so[U1]+k*so[U]-D*(uq**2-1)))
al,be=[sp.factor(sp.expand(sp.together(dm)).coeff(x)) if False else sp.factor(sp.diff(dm,x)) for x in (D,D1)]
if __name__=='__main__': print('U =',sp.factor(so[U])); print('d mu: al',al,' be',be); [print('z',s,sp.factor(al.subs(z,s)),sp.factor(be.subs(z,s))) for s in (-1,1)]
AL=[sp.lambdify(k,al.subs(z,s)) for s in (-1,1)]; BE=[sp.lambdify(k,be.subs(z,s)) for s in (-1,1)]
import numpy as np; from scipy.special import loggamma
k0=3**-.5; lam=2+3**.5
def g(q):
    p=.75/q; K=1-p*(1-k0)+q*(1+k0); mq=p*(1-k0)+q*(1+k0); m=mq*3**.5/2
    A=np.exp(loggamma(1+m)+loggamma(m)-2*loggamma(m+.5)); c=2/3**.5
    b=AL[0](K)+BE[0](K)*(m+.5)*c; a=AL[1](K)+BE[1](K)*(m-.5)*c
    return A*a/b
if __name__=='__main__':
    for al0 in (0,.5,1.,1.5,1.9,2.3): print('angle',al0,[np.round(complex(g(r*np.exp(1j*al0))),3) for r in (.02,.1,.3,.7,1.5,4,20)])
