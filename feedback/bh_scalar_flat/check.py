"""Symbolic checks for BH_SCALAR_FLAT.md. Run: uv run --with sympy python check.py"""
import sympy as sp
x0,x1,al,eta=sp.symbols('x0 x1 alpha eta',positive=True); th=sp.symbols('theta')
r=(x0-x1)/2; q=3-x1
w=sp.Function('w')(x0,x1,th)
D0=lambda f:sp.diff(f,x0); D1=lambda f:sp.diff(f,x1); Dt=lambda f:sp.diff(f,th)
lap=lambda f:-(sp.diff(sp.sin(th)*sp.diff(f,th),th))/sp.sin(th)   # nonnegative sphere Laplacian, axisymmetric
P=lambda f:4*D0(D1(f))+lap(f)/r**2
# 1. energy identity of Section 2 (free operator), a,b the multipliers
a=q**(2*al)*(q/r)**eta; b=a*r/q
W=a*D1(w)+b*D0(w); s=sp.sin(th)
J0=4*a*D1(w)**2+b*Dt(w)**2/r**2; J1=4*b*D0(w)**2+a*Dt(w)**2/r**2
Jth=-2*Dt(w)*W/r**2*s
bulk=-4*D0(a)*D1(w)**2-4*D1(b)*D0(w)**2-(D1(a/r**2)+D0(b/r**2))*Dt(w)**2
lhs=2*P(w)*W
assert sp.simplify(sp.expand(lhs-(D0(J0)+D1(J1)+Dt(Jth)/s+bulk)))==0; print('1  energy identity: ok')
c=lambda e:sp.simplify(e)
assert c(-4*D0(a)/(a/r)-2*eta)==0
assert c(-4*D1(b)/(b/q)-4*((2*al-1+eta)+(1-eta)*q/(2*r)))==0
assert c(-D0(b/r**2)/(b/r**3)-(1+eta)/2)==0
assert c(-D1(a/r**2)/(a/(r**2*q))-((2*al+eta)-(eta+2)*q/(2*r)))==0; print('2  coefficients of the bulk terms: ok')
# 3. commutators with r d_0 and with the scaling field
Z0=lambda f:r*D0(f); S=lambda f:(x0*D0(f)+x1*D1(f))
A=sp.symbols('A'); PA=lambda f:P(f)+2*A/r*D1(f)
assert sp.simplify(sp.expand(PA(Z0(w))-Z0(PA(w))-(PA(w)/2+lap(w)/(2*r**2)-2*D0(D0(w))-A/r*D0(w))))==0
assert sp.simplify(sp.expand(PA(S(w))-S(PA(w))-2*PA(w)))==0; print('3  commutators: ok')
# 4. normal operator of Box at future timelike infinity: R^2 N = A0 + R A1 on t_*^{-lam} u(R) (l-mode)
ts,R,lam=sp.symbols('t_* R lambda',positive=True); l=sp.symbols('l'); rr=sp.symbols('r',positive=True)
u=sp.Function('u')
F=ts**(-lam)*u(rr/ts)
box=2*sp.diff(F,ts,rr)+2/rr*sp.diff(F,ts)-sp.diff(F,rr,2)-2/rr*sp.diff(F,rr)+l*(l+1)/rr**2*F   # Box=-nabla^2, g=-dt_*^2-2dt_*dr+r^2dS
E=sp.symbols('E')
val=sp.simplify((ts**(lam+2)*box).subs(rr,R*ts).doit())
U=u(R); rd=lambda f:R*sp.diff(f,R)
N=-2/R*(rd(rd(U)+U)+lam*(rd(U)+U))+(-rd(rd(U))-rd(U)+l*(l+1)*U)/R**2
assert sp.simplify(val-N)==0; print('4  normal operator at future timelike infinity: ok')
# 5. zero energy operator on Schwarzschild: mode equation is Legendre's equation in z=(r-M)/M; l=0: 1 and log(1-2M/r)
M=sp.symbols('M',positive=True); f=sp.Function('f'); z=sp.symbols('z')
eq=sp.diff((rr**2-2*M*rr)*sp.diff(f((rr-M)/M),rr),rr)-l*(l+1)*f((rr-M)/M)
leg=sp.diff((z**2-1)*sp.diff(f(z),z),z)-l*(l+1)*f(z)
assert sp.simplify(eq.doit().subs(rr,M*z+M).doit()-leg.doit())==0
g0=sp.log(1-2*M/rr); assert sp.simplify(sp.diff((rr**2-2*M*rr)*sp.diff(g0,rr),rr))==0; print('5  zero energy modes: ok')
# 6. orders used in Section 5: feasibility of the choice of weights for z_*=2 and for z_*=1.76
for zs in (2,1.76):
    eK,ep,eps=1e-4,2e-4,1e-3
    bI=zs-eps; bp=bI-eps; k=bp+1-eps
    assert bp>1.75 and 2*bp+2>5+ep and 2*k-1.5>4+eK and k>bp+.5 and k>2+eK
    assert 1.2+2<=3.5-2*eps and bI>=1.2+1-(.5+eK/2) and 0<bp-(k-1.5)<1 and k-1.5>.5
print('6  weights: ok')
# 7. Lemma 1.2: symbol of D Ric(g) - delta^* D Upsilon at g' = g - k; on xi x omega it is g'^{-1}(xi,xi)/2, so it is not scalar
xi=sp.Matrix([1,2,0,1]); om=sp.Matrix(sp.symbols('w0:4'))
g=sp.diag(-1,1,1,1); gp=g+sp.Matrix(4,4,lambda i,j:sp.Rational(1,10) if {i,j}=={0,1} else 0)
def v(G,u):
    Gi=G.inv(); s=Gi*xi; return u*s-xi*sum(Gi[i,j]*u[i,j] for i in range(4) for j in range(4))/2
sym=lambda a,b:(a*b.T+b*a.T)/2
nrm=lambda G:(xi.T*G.inv()*xi)[0]
tot=lambda u:nrm(g)*u/2-sym(xi,v(g,u))+sym(xi,v(gp,u))
u=sym(xi,om); assert (tot(u)-nrm(gp)*u/2).applyfunc(sp.expand)==sp.zeros(4,4) and nrm(g)!=nrm(gp)
u=sp.diag(0,0,1,0); assert tot(u)[2,2]==nrm(g)/2; print('7  principal symbol of (1.4) is not scalar: ok')
