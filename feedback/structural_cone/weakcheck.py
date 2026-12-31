"""Exact check of the algebra in the weak-field limit system: W'=W_s+aW, a=W(0)^2 (limit of K->delta), and kernel facts: int K=1, K>=0, K=int_xi^inf-type formula reproduces int theta thetabar."""
import sympy as sp, numpy as np
L,g,D2,N,a,w0,b=sp.symbols('L g D2 N a w0 beta',real=True)
Lp=-w0*g+2*a*L+2*w0*g*sp.Rational(1,2); Np=-D2+2*a*N+2*(2*w0*g)*L; Q=L**2-b*N
print('L\'-2aL =',sp.simplify(Lp-2*a*L),'; Q\'-2aQ-[beta(D2-g^2)+beta(g-2 w0 L)^2+(2-4beta)w0^2 L^2] =',sp.simplify((2*L*Lp-b*Np-2*a*Q-(b*(D2-g**2)+b*(g-2*w0*L)**2+(2-4*b)*w0**2*L**2)).subs(a,w0**2)))
X=np.linspace(0,60,600001); x=-np.expm1(-X); e=np.exp(-X); th=np.r_[0,X[1:]/x[1:]-1]; cum=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(X))]
q=np.r_[.5,th[1:]*e[1:]/x[1:]]; I=cum(q); K=x*(I[-1]-I); print('int K = %.7f, min K = %.1e, int thetabar^2 dx = %.7f'%(cum(K)[-1],K.min(),cum(th**2*e)[-1]))
for G in (np.exp(-X),np.sin(X)*np.exp(-X/9)): t=np.r_[0,cum(x*G)[1:]/x[1:]]; print('int thetabar theta[G] dx = %.7f, int K G dxi = %.7f'%(cum(th*t*e)[-1],cum(K*G)[-1]))
