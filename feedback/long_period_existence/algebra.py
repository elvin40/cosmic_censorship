"""Symbolic checks: characteristic polynomial of the steady response at infinity; circle of the stationary waves; ends of the circle and the boost; hyperbola law."""
from sympy import *
z,g,x,y=symbols('z g x y'); M=Matrix([[-1-1/g,-2/g,-2/g],[2,-2,0],[0,2,0]]); assert simplify((z*eye(3)-M).det()-(z+2)*(g*z**2+(1+g)*z+4)/g)==0
p=x+I*y; G=Rational(4,3)*(x**2+y**2); e=expand(p**2+(1-G)*p/2+3*G/4); e=expand(e.subs(y,sqrt(3-(x-Rational(3,2))**2))); xs=Rational(-1,10)
assert abs(N(e.subs(x,xs)))<1e-12 and abs(N(e.subs(x,1)))<1e-12                     # the circle |p-3/2|^2=3 solves p^2+(1-g)p/2+3g/4=0
L=2+sqrt(3); a=Rational(3,2)-sqrt(3); assert simplify(Rational(4,3)*a**2-(7-4*sqrt(3)))==0 and simplify((7-4*sqrt(3))*L**2-1)==0 and simplify(sqrt(3)/2+L*a)==0
c,U=symbols('c U',positive=True); gg=c**2/(3*U**2); assert simplify((-2*diff(gg,U))-4*sqrt(3)*gg**Rational(3,2)/c)==0                     # dU=2ds
print('all checks passed')
