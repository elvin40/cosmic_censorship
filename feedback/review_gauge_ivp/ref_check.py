"""Independent checks for REVIEW_GAUGE_IVP.md (seconds)."""
import sympy as sp, random
# 1. Exact boost of Minkowski: frame orders of du', dr', r'dtheta' in the frame du, dr, r dtheta at fixed u, r->oo.
u,th,s,rho=sp.symbols('u theta s rho',real=True); r=1/rho
c,S=sp.cosh(s),sp.sinh(s)
R=sp.Symbol('R',positive=True); t=u+R; z=R*sp.cos(th); x=R*sp.sin(th)
tp=c*t+S*z; zp=S*t+c*z; rp=sp.sqrt(x**2+zp**2); up=tp-rp; thp=sp.atan2(x,zp)
def lead(e,n=2):
    v=[sp.N(e.subs({u:sp.Rational(7,5),th:sp.Rational(9,10),s:sp.Rational(1,5)}).subs(R,10**k),40) for k in(6,7)]
    if abs(v[0])<1e-30: return 99
    return round(float(-sp.log(abs(v[1]/v[0]),10)),3)
print('du  -> (du,dr,r dth) orders',[lead(e) for e in(sp.diff(up,u),sp.diff(up,R),sp.diff(up,th)/R)])
print("dr' -> orders",[lead(e) for e in(sp.diff(rp,u),sp.diff(rp,R),sp.diff(rp,th)/R)])
print("r'dth' -> orders",[lead(rp*e) for e in(sp.diff(thp,u),sp.diff(thp,R),sp.diff(thp,th)/R)])
o=[lead(e) for e in(sp.diff(up,u),sp.diff(up,R),sp.diff(up,th)/R)]
assert o[0]==0 and o[1]>=.99 and o[2]>=.99      # so Lemma 3.3 item 3 holds for s != 0
# 2. H2 (EqDFTFourierScriDecay): beta_scri >= beta_iota - min(beta_K,1-eps), beta_scri=gamma+1, beta_iota=beta'+2
def cond(gam,bp,bK,eps=1e-3): return gam+1>=bp+2-min(bK,1-eps)
eK=1e-2
bad=[]; 
for _ in range(20000):
    be=random.uniform(1.52,1.98); gm=random.uniform(be+.005,1.995); e0=1e-3; ka=be+1-e0
    if not cond(gm,min(be,1.25),.5+eK/2): bad.append(gm)
    bp=be-.5                                         # repair
    assert .5+eK/2<bp<1.5+eK/2 and bp>be-1 and cond(gm,bp,.5+eK/2)
    assert cond(gm,be,ka-1.5) and cond(gm,be,be-e0/2)   # applications 2 and 3 as in the text
print('first application violated, gamma_- range',min(bad),max(bad),'fraction',len(bad)/20000)
assert max(bad)<1.75
# 3. multiplier: divergence identity with b=nu*a*r, flat r, arbitrary w(x0,x1) and one angular mode l
x0,x1,N,eta,nu,L=sp.symbols('x0 x1 N eta nu L',positive=True); w=sp.Function('w')(x0,x1); rr=(x0-x1)/2
a=sp.exp(-N*x1)*rr**(-eta); b=nu*a*rr; w0,w1=sp.diff(w,x0),sp.diff(w,x1)
lhs=2*(4*sp.diff(w,x0,x1)+L*w/rr**2)*(a*w1+b*w0)
J0=4*a*w1**2+b*L*w**2/rr**2; J1=4*b*w0**2+a*L*w**2/rr**2
K=2*eta*a/rr*w1**2+(4*N+2*(1-eta)/rr)*nu*a*rr*w0**2+(N-(2+eta)/(2*rr)+nu*(1+eta)/2)*a/rr**2*L*w**2
assert sp.simplify(lhs-sp.diff(J0,x0)-sp.diff(J1,x1)-K)==0
print('(4.4) ok')
# 4. model tail: phi=t/(t^2-r^2)^2 -> coefficients of rho^j on tau=0 (u=T) scale like T^{j-3}
T=sp.Symbol('T',positive=True)
e=sp.series(((T+1/rho)/(T**2*(T+2/rho)**2)),rho,0,6).removeO()
print([sp.simplify(e.coeff(rho,j)) for j in range(1,6)])
