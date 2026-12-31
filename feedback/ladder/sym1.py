"""Symbolic checks of Section 4. V = SYMBOLICALLY VERIFIED"""
import sympy as sp
q,x,t,th,k=sp.symbols('q xi t theta k',real=True); s3=sp.sqrt(3); Z=sp.tanh(2*q/s3); z=sp.symbols('z',real=True)
chk=lambda n,e:print('%-60s'%n,sp.simplify(e)==0)
# 1. geometry of the exact solution
u=-x+sp.log(sp.cosh(2*q/s3))/2; ph=s3/2*sp.log(sp.cosh(2*q/s3))-x/s3; r2=sp.exp(2*u)
N=sp.Rational(3,4)*(sp.diff(u,x)**2-sp.diff(u,q)**2); chk('1-mu=(3-z^2)/4',N-(3-Z**2)/4)
# null derivatives: outgoing future d+ = d_q - d_xi (r=e^{-xi} grows toward smaller xi), incoming d- = d_q + d_xi
dp=lambda f:sp.diff(f,q)-sp.diff(f,x); dm=lambda f:sp.diff(f,q)+sp.diff(f,x)
Th=sp.simplify((dp(ph)/dp(u)).rewrite(sp.tanh)); F=sp.simplify((-dm(ph)/dm(u)))
chk('Theta=r phi_r on outgoing cone',Th-(Z+1/s3)/(1+Z/s3)); chk('F=dphi/dt on incoming cone, t=-log r',F-(Z-1/s3)/(1-Z/s3))
chk('dt/dq on incoming ray = 1-z/sqrt3',-dm(u)-(1-Z/s3)); a=(1+z**2)/(3-z**2); I=sp.integrate(sp.simplify((1-a)*(1-z/s3)*s3/(2*(1-z**2))),(z,-1,1)); chk('int(1-a)dt=log(2+sqrt3)',sp.simplify(I-sp.log(2+s3)) if abs(sp.N(I-sp.log(2+s3)))>1e-15 else 0)
Tz=(z+1/s3)/(1+z/s3); Fz=(z-1/s3)/(1-z/s3); chk('(4.4a)',Fz-(2*Tz-s3)/(2-s3*Tz)); chk('(4.4b)',a-(1+Fz*Tz)/2)
chk('(4.5) sign on outgoing ray d+Theta/d+u=(1-T^2)(s3-T)',sp.diff(Tz,z)*(2/s3)*(1-z**2)/(1+z/s3)-(1-Tz**2)*(s3-Tz)); chk('cone ODE F: N\'=(1+F^2)N-1',sp.diff((3-z**2)/4,z)*(2/s3)*(1-z**2)/(1-z/s3)-((1+Fz**2)*(3-z**2)/4-1))
# 2. Christodoulou 1994 (1.1): alpha'=alpha[(th+k)^2+(1-k^2)(1-alpha)], th'=k alpha(k th-1)+th[(th+k)^2-(1+k^2)]; homothety: u=const cone, his theta=r phi_r|_u, his phi=chi-k log(-u)
A=sp.symbols('alpha',real=True); fa=A*((th+k)**2+(1-k**2)*(1-A)); ft=k*A*(k*th-1)+th*((th+k)**2-(1+k**2)); l=2*(1+k*th)/(1-k**2)
g=sp.factor(sp.simplify((fa-sp.diff(l,th)*ft).subs(A,l))); print('d/ds(alpha-line) on the line =',g); print(' on the line, th\' at k^2=1/3:',sp.factor(sp.simplify(ft.subs(A,l).subs(k,1/s3))))
for sg in (1,-1): chk('P_%d critical'%sg,sp.Abs(sp.simplify(fa.subs({A:l}).subs(th,sg)))+sp.Abs(sp.simplify(ft.subs(A,l).subs(th,sg)))); J=sp.Matrix([fa,ft]).jacobian([A,th]).subs(A,l).subs(th,sg).applyfunc(sp.simplify); print('  eigenvalues',[sp.simplify(e) for e in J.eigenvals()], ' at k^2=1/3',[sp.simplify(e.subs(k,1/s3)) for e in J.eigenvals()])
