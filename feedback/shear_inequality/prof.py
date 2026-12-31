"""Drift-free exteriors with chihat_thth=lam sin^2 P(y), P=1/(sin^2+d): eigenvalue lam (first-order rotation smooth) and the exterior."""
import sys; sys.path.insert(0,'../cone_hidden')
import numpy as np, ext
from numpy.polynomial import legendre as Le
from scipy.linalg import eig
def eig1(P,n=48):
    Y,_=Le.leggauss(n); V=Le.legvander(Y,n-1); dV=np.array([Le.legval(Y,Le.legder(np.eye(n)[k])) if k else 0*Y for k in range(n)]).T; D=dV@np.linalg.inv(V)
    # operator of branch.py: S_q[m]/s^2 for m=(1-y^2)M, coefficients recomputed here
    import sympy as sp
    y=sp.Symbol('y'); M=sp.Function('M')(y); u=1-y**2; s=sp.sqrt(u); dd=lambda f:-s*sp.diff(f,y)
    m=u*M; z=dd(u*m)/(4*u); op=sp.expand(sp.simplify((s*dd(z/s)-m/2)/u))
    f=[sp.lambdify(y,op.coeff(q)+0*y,'numpy') for q in(sp.Derivative(M,(y,2)),sp.Derivative(M,y),M)]
    A=np.diag(f[0](Y))@D@D+np.diag(f[1](Y))@D+np.diag(f[2](Y)*np.ones(n)); w=eig(-A,np.diag((1-Y**2)*P(Y)))[0]; w=w[np.isfinite(w)]; w=w[abs(w.imag)<1e-6].real; return min(w[w>0])
for d in(1e9,1,.3,.1,.03):
    P=lambda y,d=d:(1/(1-y*y+d) if d<1e8 else 1+0*y); l=eig1(P); sup=2**.5*l*(1/(1+d) if d<1e8 else 1)
    print('d',d,'lam',l,'sup|chihat|',sup,flush=True)
    for n in((24,32) if d>=.1 else ()):
        o=ext.run(l,P=P,n=n,r1=1e3); TH=o['TH']; print('   n',n,o['kind'],'r_end %.4g'%o['rend'],'min theta(1+r/2) %.4f'%np.min(TH*(1+o['r'][:,None]/2)),'residual %.1e'%o['res'],flush=True)
