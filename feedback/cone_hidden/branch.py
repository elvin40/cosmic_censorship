"""Drift-free data (round, h_thth=lam sin^2 th): values lam at which a first-order rotation Y=eps w(th)d_phi keeps N smooth.
S_q[m] = -lam sin^2 th * m, S_q = s (z/s)' - m/2, z=(s^2 m)'/(4 s^2), m=s w' = s^2 M(y)."""
import numpy as np, sympy as sp
from scipy.linalg import eig
y=sp.Symbol('y'); M=sp.Function('M')(y); u=1-y**2; s=sp.sqrt(u)
d=lambda f: -s*sp.diff(f,y)
m=u*M; z=d(u*m)/(4*u); op=sp.simplify((s*d(z/s)-m/2)/u); print('S_q/s^2 =',sp.expand(op))
c2,c1,c0=[sp.expand(op).coeff(sp.Derivative(M,(y,2))),sp.expand(op).coeff(sp.Derivative(M,y)),sp.expand(op).coeff(M)]
from numpy.polynomial import legendre as Le
for n in(16,24,32):
    Y,_=Le.leggauss(n); V=Le.legvander(Y,n-1); dV=np.array([Le.legval(Y,Le.legder(np.eye(n)[k])) if k else 0*Y for k in range(n)]).T
    D=dV@np.linalg.inv(V); f=[sp.lambdify(y,c+0*y,'numpy') for c in(c2,c1,c0)]
    A=np.diag(f[0](Y))@D@D+np.diag(f[1](Y))@D+np.diag(f[2](Y)*np.ones(n))
    w,v=eig(-A,np.diag(1-Y**2)); w=np.sort_complex(w[np.isfinite(w)]); print(n,w[:4])
lam=w[0].real; print('lambda_c',lam,'sup|chihat| = sqrt2*lam =',2**.5*lam,'lower bound of Theorem: 3/(1+sqrt3) =',3/(1+3**.5))
