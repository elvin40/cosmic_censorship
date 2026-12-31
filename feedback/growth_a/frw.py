"""Exact spectrum of the smooth self-similar interior K=1/3 (flat Friedmann, massless scalar, a^2 ~ |eta|).
R=(-eta)^d F(z), z=(R/eta)^2, solves R''+R'/eta=Lap R  <=>  F=2F1(-d/2,-d/2;3/2;z). (1-z)^(3/2+d) coefficient ~ 1/Gamma(-d/2)^2. Rate per T=-log(proper time): -2d/3."""
import sympy as sp
d,z=sp.symbols('d z');n=sp.symbols('n',integer=True)
# recursion of 4z(th-d/2)^2F = 4th(th+1/2)F against 2F1
r=(n-d/2)**2/((n+1)*(n+sp.Rational(3,2)))
c=lambda a,b,c0:(a+n)*(b+n)/((c0+n)*(n+1))
assert sp.simplify(r-c(-d/2,-d/2,sp.Rational(3,2)))==0
e,R=sp.symbols('eta R')
for k in range(4):
    F=sum(sp.rf(-k,j)**2/(sp.rf(sp.Rational(3,2),j)*sp.factorial(j))*(R/e)**(2*j) for j in range(k+1));u=sp.expand(e**(2*k)*F)
    assert sp.simplify(sp.diff(u,e,2)+sp.diff(u,e)/e-sp.diff(R**2*sp.diff(u,R),R)/R**2)==0
    print('d=%d rate %.4f  mode'%(2*k,-4*k/3),u)
# background: a=|eta|^(1/2), Friedmann with Ric=2dphi^2: 3H^2=phidot^2; K=1/3 on the past cone: 2m/r=(R a H)^2, a_eta/a=1/(2eta)
mu=(R/(2*e))**2;print('mu on R=-eta:',mu.subs(R,-e),' a_C=mu/(1-mu)=',(mu/(1-mu)).subs(R,-e))
