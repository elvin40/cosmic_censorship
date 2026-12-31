"""Exact check: D = (1/2) d_eta log(h_phiphi G) (contraction rate of the discs orthogonal to z-hat) for g_eps on eta=1.
Prints numerator/denominator coefficients of D and of D-1/2, D-1 in rho^2, eps^2."""
import sympy as sp
h,r,e,x,y=sp.symbols('eta rho epsilon x y',positive=True)
G=h**4+e**2*r**4; H=h**2+e**2*r**2; A=e*r**2*h**2*(r**2-h**2)/H
hpp=sp.factor(sp.together(H/G*A**2+r**2*h**2*G/H))
print('h_phiphi =',hpp); print('det/W^2 =',sp.simplify((H/G*hpp-(H/G*A)**2)/(r*h)**2))
D=sp.factor(sp.together(sp.diff(sp.log(hpp*G),h)/2)).subs(h,1)
for c in (0,sp.Rational(1,2),1):
    n,d=sp.fraction(sp.together((D-c).subs({r:sp.sqrt(x),e:sp.sqrt(y)})))
    print('D -',c,': num',sp.Poly(sp.expand(n),x,y).as_expr(),'| den',sp.factor(d))
