"""Hand-derived scalar statements checked symbolically."""
import sympy as sp
u=sp.symbols('u',positive=True); D=1+u+u**2; p=[-u/D,(1+u)/D,u*(1+u)/D]
T2=sum((a*(1-a))**2 for a in p); P=p[0]*p[1]*p[2]; rate=-2*p[0]
print('T^2+2P=0:',sp.simplify(T2+2*P)==0,' (rate/T)^2=2D/(1+u)^2:',sp.simplify(rate**2/T2-2*D/(1+u)**2)==0,' at u=1:',sp.simplify((rate**2/T2).subs(u,1)),' limit:',sp.limit(rate**2/T2,u,sp.oo))
# equal twist coefficient off the center, vacuum Kasner against scalar Kasner (7,1,1)/9
W=(p[1]-p[0])*(1-p[0])*(1-p[1]); U=sp.nsolve(W-sp.Rational(2,3)*sp.Rational(2,9)*sp.Rational(8,9),u,14); print('W=32/243 at u =',U,'vacuum rate',rate.subs(u,U).evalf(),' scalar (7,1,1)/9 rate -2/9')
# real quadratic form of the reduced operator: the first-order (twist) term is a divergence
x,y=sp.symbols('x y'); f=sp.Function('f')(x,y); a=[sp.Function('a%d'%i)(x,y) for i in(1,2)]; X=(x,y)
print('twist term * u = divergence:',sp.simplify(f*sum(a[i]*sp.diff(f,X[i])+sp.diff(a[i]*f,X[i]) for i in(0,1))-sum(sp.diff(a[i]*f**2,X[i]) for i in(0,1)))==0)
# Greenhill, simply supported in the shaft frame: -v''-i M v'-P v=0 on (0,pi), EI=1
k,M,Pz=sp.symbols('k M P',real=True); z=sp.symbols('z',real=True); v=sp.exp(-sp.I*M*z/2)*sp.sin(z)
print('Greenhill threshold P=1-M^2/4:',sp.simplify((sp.diff(v,z,2)+sp.I*M*sp.diff(v,z)+Pz*v).subs(Pz,1-M**2/4))==0)
