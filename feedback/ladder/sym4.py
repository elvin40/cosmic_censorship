"""(a) plateau dispersion (4.6) from the same general system; (b) scattering matrix of (4.8); (c) quantities along C; (d) other-dimension test of the half-turn formula"""
import sympy as sp, mpmath as mp, numpy as np
a,b=sp.symbols('a b'); U,L,P=sp.symbols('U L P'); R=sp.Rational
# plateau u=rho, omega=rho+log2/2, phi=T ; perturbation e^{a rho+b T}; q->T, xi->rho
u2=a**2*U-4*(-a*U)-4*L; e1=sp.expand(b**2*U-u2)                                   # u_TT-u_rr+2(u_T^2-u_r^2)=-e^{2l}, e^{2l}=2
e2=sp.expand(b**2*P-(a**2*P-2*(b*U-a*P))); W=U+L
c1=sp.expand(b**2*U+a**2*U+2*a*U-2*(a*W+a*U)+2*b*P); c2=sp.expand(a*b*U+b*U-(b*U)-(b*W)+a*P)
M=sp.Matrix([[sp.expand(e).coeff(x) for x in (U,L,P)] for e in (e1,e2,c1,c2)]); g=0
for r in ((0,1,2),(0,1,3),(0,2,3),(1,2,3)): g=sp.gcd(g,sp.factor(M[list(r),:].det()))
print('plateau dispersion (common factor of all minors):',sp.factor(g))
for k in (sp.sqrt(3)/3,): print('self-similar exponents a=kb:',sp.solve((k**2*b**2+2*k*b+4-b**2),b),' a=-kb:',sp.solve((k**2*b**2-2*k*b+4-b**2),b))
# (b) Y''+[-mu^2-sech^2/4]Y=0, x=2q/sqrt3, mu^2=(3/4)((k-1)^2+2). e^{mu x} at -inf -> A e^{mu x}+B e^{-mu x}
mp.mp.dps=30
AB=lambda m:(mp.gamma(1+m)*mp.gamma(m)/mp.gamma(m+.5)**2,-1/mp.sin(mp.pi*m))
def num(m):
    f=lambda x,y:[y[1],(m*m+mp.sech(x)**2/4)*y[0]]; X=mp.mpf(18); s=mp.odefun(f,-X,[mp.e**(-m*X),m*mp.e**(-m*X)],tol=mp.mpf(10)**-16); xs=X*0+9; y,yp=s(xs); return (y+yp/m)/2*mp.e**(-m*xs),(y-yp/m)/2*mp.e**(m*xs)
for m in (mp.mpf('.7'),mp.mpc('.4','.9')): print('mu',mp.nstr(m,3),'closed form',[mp.nstr(v,10) for v in AB(m)],'integrated',[mp.nstr(v,10) for v in num(m)])
m=mp.mpc(0,'.8'); A,B=AB(m); print('mu imaginary: |A|^2-|B|^2 =',mp.nstr(abs(A)**2-abs(B)**2,12))
