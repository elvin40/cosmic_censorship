"""Linear Lyapunov function at K=1/3. U_tt+U_t/t=Lap U, t=-eta>0, past cone R=t. L=t^3*int_{R<t}(U_t^2+U_R^2)R^2dR, s=-log t: claim dL/ds = -L-2... <= -L."""
import sympy as sp,random
t,R=sp.symbols('t R',positive=True); C=sp.symbols('c0:4')
def mode(n):   # t^{2n} * even polynomial in R/t
    a=[1]
    for k in range(n): a.append(sp.Rational((2*n-2*k)**2,(2*k+2)*(2*k+3))*a[-1])
    return sum(a[k]*R**(2*k)*t**(2*n-2*k) for k in range(n+1))
U=sum(c*mode(n) for n,c in enumerate(C)); print('equation residual',sp.expand(sp.diff(U,t,2)+sp.diff(U,t)/t-sp.diff(R**2*sp.diff(U,R),R)/R**2))
e=sp.expand((sp.diff(U,t)**2+sp.diff(U,R)**2)*R**2); E=sp.integrate(e,(R,0,t)); L=t**3*E; dL=-t*sp.diff(L,t)
K=sp.integrate(sp.expand(sp.diff(U,t)**2*R**2),(R,0,t)); G=sp.integrate(sp.expand(sp.diff(U,R)**2*R**2),(R,0,t)); fl=sp.expand((sp.diff(U,t)+sp.diff(U,R))**2).subs(R,t)*t**2
print('identity dL/ds + L + 2 t^3 int U_R^2 + t^4*flux =',sp.expand(dL+L+2*t**3*G+t**4*fl), '; flux at C of (U_t+U_R)^2')
