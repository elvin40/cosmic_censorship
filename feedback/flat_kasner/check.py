"""Checks for FLAT_KASNER.md. Runs in seconds."""
import sympy as sp, random, math
# 1. Identity (3.1) in Minkowski space, for a harmonic function with inhomogeneous lapse and an accelerated curve
T,X,Y,Z,s=sp.symbols('T X Y Z s',real=True); c=[T,X,Y,Z]; eta=sp.diag(-1,1,1,1)
tau=T+sp.Rational(3,10)*sp.sin(X)*sp.cos(T)+sp.Rational(1,5)*sp.sin(Y)*sp.sin(T)
assert sp.simplify(-sp.diff(tau,T,2)+sum(sp.diff(tau,q,2) for q in c[1:]))==0
grad=sp.Matrix([sp.diff(tau,q) for q in c]); up=eta*grad
W=sp.sqrt(-(grad.T*up)[0]); n=-up/W          # future unit normal, N=1/W
dn=sp.Matrix(4,4,lambda i,j: sp.diff(n[i],c[j]))
theta=-sum(dn[i,i] for i in range(4))        # contraction positive
curve=[s,sp.sin(s)/3+s**2/10,s/4,sp.cos(s)/5]
V=sp.Matrix([sp.diff(q,s) for q in curve]); A=sp.Matrix([sp.diff(q,s,2) for q in curve])
on=dict(zip(c,curve)); nc=n.subs(on); E=-(V.T*eta*nc)[0]; u=V-E*nc
Kuu=-(u.T*eta*(dn.subs(on)*u))[0]
res=sp.diff(sp.log(E/W.subs(on)),s)+E*(theta.subs(on)-Kuu/E**2)+(A.T*eta*nc)[0]/E
for v in (.1,.37,.8,1.2): assert abs(sp.N(res.subs(s,v)))<1e-12
print('1 identity (3.1): residual 0 at four points')
# 2. Gowdy: kappa - lambda_i, with |U|=p, |J|=j
p,j=sp.symbols('p j',nonnegative=True); ka=(3+p**2+j**2)/4
assert sp.simplify(ka-(1+p)/2-((p-1)**2+j**2)/4)==0 and sp.simplify(ka-(p**2+j**2-1)/4-1)==0
print('2 Gowdy: kappa-lambda = ((|U|-1)^2+|J|^2)/4 and 1')
# 3. lambda_2+lambda_3 >= -(2/3) R_+/theta
for _ in range(200000):
    l=[random.gauss(0,1) for _ in range(3)]; th=sum(l)
    if th>1e-6:
        R=sum(x*x for x in l)-th*th; assert th-max(l)>=-2/3*max(R,0)/th-1e-9
print('3 eigenvalue inequality: 200000 samples')
# 4. Example 7: P=tau, Q=0, lambda=tau is flat Kasner, smooth across w=t^2=0
t,th,w,d=sp.symbols('t theta w d')
# -dt^2+t^2 dy^2 with w=t^2, d=y-ln t : -dt^2+t^2(dd+dt/t)^2 = t^2 dd^2+2 t dt dd = w dd^2 + dw dd
a,b=sp.symbols('dt dd'); assert sp.expand(-a**2+t**2*(b+a/t)**2-(t**2*b**2+2*t*a*b))==0
print('4 example: -dt^2+t^2dy^2 = w dd^2+dw dd, regular at w=0')
# 5. Kasner: 1-p_max = 1/(1+u+u^2); entry sizes for h=1/u
U=sp.symbols('u',positive=True); S=1+U+U**2
assert sp.simplify(1-U*(1+U)/S-1/S)==0
print('5 area rate c/kappa = 1/(1+u+u^2)')
