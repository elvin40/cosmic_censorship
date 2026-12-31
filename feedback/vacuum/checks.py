"""Checks for VACUUM.md. Run: ../.venv/bin/python checks.py"""
import sympy as sp, numpy as np
th,ph,eps,k=sp.symbols('theta phi epsilon kappa',positive=True); X=[th,ph]
g=sp.diag(1,sp.sin(th)**2); gi=g.inv()
def G(a,b,c): return sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in(0,1))/2
def nab1(w): return sp.Matrix(2,2,lambda a,b: sp.diff(w[b],X[a])-sum(G(c,a,b)*w[c] for c in(0,1)))  # nabla_a w_b
def tf(w):
    n=nab1(w); s=n+n.T; tr=sum(gi[a,b]*n[a,b] for a in(0,1) for b in(0,1)); return (s-tr*g).applyfunc(sp.simplify)
def div2(S): # div of symmetric 2-tensor
    def n2(c,a,b): return sp.diff(S[a,b],X[c])-sum(G(d,c,a)*S[d,b]+G(d,c,b)*S[a,d] for d in(0,1))
    return sp.Matrix([sp.simplify(sum(gi[c,a]*n2(c,a,b) for a in(0,1) for c in(0,1))) for b in(0,1)])
def Lie(v,S): return sp.Matrix(2,2,lambda a,b: sum(v[c]*sp.diff(S[a,b],X[c])+S[c,b]*sp.diff(v[c],X[a])+S[a,c]*sp.diff(v[c],X[b]) for c in(0,1)))
def calL(v,f): # RSR script-L
    vl=g*v; S=tf(vl); d=sum(gi[a,b]*nab1(vl)[a,b] for a in(0,1) for b in(0,1))
    SF=S*gi*f; return (Lie(v,f)-(SF+SF.T)/2-d*f/2).applyfunc(sp.simplify)
# 1. axisymmetric twist b = beta(theta) d_phi, f = p(dth^2-sin^2 dph^2)+ 2 q sin dth dph
beta,p,q=[sp.Function(n)(th) for n in('beta','p','q')]
v=sp.Matrix([0,beta]); f=sp.Matrix([[p,q*sp.sin(th)],[q*sp.sin(th),-p*sp.sin(th)**2]])
m=sp.diff(beta,th)*sp.sin(th); r=calL(v,f)
assert sp.simplify(r[0,0]-m*q)==0 and sp.simplify(r[0,1]+m*p*sp.sin(th))==0
print('1 ok: L(p,q)=m(q,-p), m=beta_theta sin(theta)')
# 2. H_1 = tf(eta)-(1/4)trchi*S, eta=(1/4)div S, trchi=2 (corrected coefficients, as in arXiv:2205.11715)
for l in(2,3,4):
    Y=sp.legendre(l,sp.cos(th)); w=sp.Matrix([0,sp.simplify(sp.sin(th)*sp.diff(Y,th))])
    S=tf(w); H=(tf(div2(S)/4)-S/2).applyfunc(sp.simplify)   # trchi=2: -(1/4)*2*S
    c=sp.simplify(H[0,1]/S[0,1]); assert sp.simplify(c+sp.Rational(l*(l+1),4))==0
print('2 ok: H_1=-(l(l+1)/4) S on odd modes')
# 3. shear-free zero: 2a-2a^2=-4k ; jets
a=(1-sp.sqrt(1+8*k))/2; assert sp.simplify(2*a-2*a**2+4*k)==0
print('3 pole exponent m=0:',sp.series(2*k-a,k,0,3))
# 4. flat-wave mode: coefficient of (-v)^(d+1) for degree d=-2+i mu
mu=sp.symbols('mu',real=True); t,rr=sp.symbols('t r')
for l in range(0,5):
    d=-2+sp.I*mu; h=lambda s:(-s)**(d+l+1)
    F=(h(t+rr)-h(t-rr))/rr
    for _ in range(l): F=sp.diff(F,rr)/rr
    F=rr**l*F
    box=sp.diff(F,t,2)-sp.diff(F,rr,2)-2*sp.diff(F,rr)/rr+l*(l+1)*F/rr**2
    assert abs(sp.N(box.subs({mu:sp.Rational(7,10),t:-2,rr:sp.Rational(3,5)}),40))<1e-9
    cf=sp.Mul(*[sp.I*mu+j for j in range(l)])+0*mu
    e=sp.Float('1e-9',40); val=sp.N(F.subs({mu:sp.Rational(7,10),t:-1,rr:1-e}),30)/sp.N(e**(d+1).subs(mu,sp.Rational(7,10)),30)
    assert abs(val/((-1)**l*sp.N(sp.sympify(cf).subs(mu,sp.Rational(7,10))))-1)<1e-6
print('4 ok: singular coefficient (-1)^l prod_{j<l}(i mu+j)')
# 5. leading-order model only (drops the O(eps^2) gradient part of b). RSR-type axisymmetric seed: size of f_0 = (eps L_1-2k)^{-1} eps H_1
n=400001; T=np.linspace(1e-4,np.pi-1e-4,n); gam=0.3
def step(x):
    x=np.clip(x,1e-12,1-1e-12); A=np.exp(-1/x); B=np.exp(-1/(1-x)); return A/(A+B)
D=lambda y:np.gradient(y,T,edge_order=2)
def f0(aa,e):
    s=np.sin(T); c=np.cos(T)
    # S = a sin*(dth dph+dph dth); (div S)_ph = (a s^2)'/s ; eta=div S/4 ; tf(w_ph) offdiag/s = s*(w/s^2)'
    w=.25*D(aa*s**2)/s; hh=s*D(w/s**2)-aa/2
    k1=np.trapezoid(aa**2*s,T)/16; K=e**2*k1
    P=e*aa*e*hh; Q=-2*K*e*hh; den=(e*aa)**2+4*K**2+1e-300; sz=np.sqrt(2)*np.hypot(P,Q)/den
    return sz.max(),np.sqrt(np.trapezoid(sz**2*s,T)*2*np.pi)
seed=step((T-gam)/gam)*step((np.pi-gam-T)/gam); sgn=np.sin(2*T)*np.sin(T)
for nm,aa in(('RSR seed',seed),('sign-changing a',sgn)):
    for e in(.1,.03,.01,.003,.001): x,l2=f0(aa,e); print(nm,e,'sup %.3g  sup*eps %.3g  L2 %.3g  L2*eps %.3g'%(x,x*e,l2,l2*e))
