# Checks for MODULI.md. Run: ../.venv/bin/python check.py
import sympy as sp
from itertools import permutations
R=sp.Rational
# --- 1. flat, scalar, rate 0: (1-x^2)F''+l(l+1)F=0, x=t/r
x=sp.symbols('x')
for l in range(1,6):
    P=sp.legendre(l,x); W=sum(sp.legendre(k-1,x)*sp.legendre(l-k,x)/k for k in range(1,l+1))
    # x<-1: Q_l = P_l*arccoth(x) - W decays at x=-oo (the center)
    Q=P*sp.log((x+1)/(x-1))/2-W
    Fc=sp.expand((1-x**2)*sp.diff(Q,x)); Fs=sp.expand((1-x**2)*sp.diff(P,x))
    ode=lambda F: sp.simplify((1-x**2)*sp.diff(F,x,2)+l*(l+1)*F)
    assert ode(Fc)==0 and ode(Fs)==0
    # center: Q_l ~ x^{-l-1}, so Fc ~ x^{-l} (regular: r^l); Fs ~ x^{l+1} (irregular)
    c=sp.N((Fc*x**l).subs(x,-10**4),30); assert abs(c)<10
    a=sp.limit(Fc,x,-1,'-'); y=sp.symbols('y',positive=True)
    # near x=-1-y: Fc = a + c1*y*log y+..., expected c1 = +l(l+1)a/2 (y=-(1+x))
    c1=sp.limit(sp.diff(Fc,x,1).subs(x,-1-y)*-1/sp.log(y),y,0,'+')
    print('l',l,'trace on N',a,'coefficient of y log y',c1,'expected',sp.Rational(l*(l+1),2)*a,'| smooth-at-N solution at x=-1,1:',Fs.subs(x,-1),Fs.subs(x,1))
    assert sp.simplify(c1-R(l*(l+1),2)*a)==0 and a!=0
# --- 2. curvature tools
def curv(g,X):
    n=4; gi=g.inv().applyfunc(sp.simplify)
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    r=lambda a,b,c,d: sp.diff(G[a][b][d],X[c])-sp.diff(G[a][b][c],X[d])+sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in range(n))
    Rm=[[[[r(a,b,c,d) for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    return Rm,sp.Matrix(n,n,lambda b,d: sum(Rm[a][b][a][d] for a in range(n)))
def lie(K,g,X): return sp.Matrix(4,4,lambda a,b: sum(K[c]*sp.diff(g[a,b],X[c])+g[c,b]*sp.diff(K[c],X[a])+g[a,c]*sp.diff(K[c],X[b]) for c in range(4)))
t,X1,Y,Z=sp.symbols('t x y z',positive=True); X=[t,X1,Y,Z]; e=sp.symbols('e')
g0=sp.diag(-1,t**R(-2,3),t**R(4,3),t**R(4,3)); K=[t,R(4,3)*X1,Y/3,Z/3]
lap=lambda f: sp.diff(f,Y,2)+sp.diff(f,Z,2)
def twist(q):    # psi solves d_t(t^-1 psi_t)=t^(-7/3) Lap psi ; h=2 t^(-2/3) dx (A_y dy+A_z dz), A=*d psi
    psi=q-R(9,8)*t**R(2,3)*lap(q)+R(81,64)*t**R(4,3)*lap(lap(q))
    assert sp.simplify(sp.diff(sp.diff(psi,t)/t,t)-t**R(-7,3)*lap(psi))==0
    h=sp.zeros(4); h[1,2]=h[2,1]=t**R(-2,3)*sp.diff(psi,Z); h[1,3]=h[3,1]=-t**R(-2,3)*sp.diff(psi,Y)
    return h
def pont(Rm):
    s=0
    for p in permutations(range(4)):
        a,b,c,d=p; s+=sp.LeviCivita(*p)*sum(Rm[i][j][a][b]*Rm[j][i][c][d] for i in range(4) for j in range(4))
    return s/t
d1=lambda f: sp.simplify(sp.diff(f,e).subs(e,0))
q={'n=y^2 (+z^2 part)':Y**4/12,'n=yz':(Y**3*Z)/6,'n=z^2':Z**4/12}
for name,f in q.items():
    h=twist(f); g=g0+e*h
    assert (lie(K,h,X)-2*h).applyfunc(sp.simplify)==sp.zeros(4)
    gi0=g0.inv(); gi=gi0-e*gi0*h*gi0   # exact inverse not needed at first order
    # first-order curvature with truncated inverse
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
    r=lambda a,b,c,d: sp.diff(G[a][b][d],X[c])-sp.diff(G[a][b][c],X[d])+sum(G[a][c][k]*G[k][b][d]-G[a][d][k]*G[k][b][c] for k in range(4))
    Rm=[[[[r(a,b,c,d) for d in range(4)] for c in range(4)] for b in range(4)] for a in range(4)]
    ric=sp.Matrix(4,4,lambda b,d: d1(sum(Rm[a][b][a][d] for a in range(4))))
    assert ric==sp.zeros(4)
    print('Kasner twist mode',name,': L_K h=2h, linearized Ric=0, d(*R.R) =',sp.factor(d1(pont(Rm))))
# exponent mode: dp=(0,1,-1) keeps both Kasner relations to first order; frame tidal eigenvalues p(1-p)/t^2
p=sp.symbols('p'); print('exponent mode: d(E22-E33) t^2 =',2*sp.diff(p*(1-p),p).subs(p,R(2,3)),'(nonzero => dPsi_0 != 0)')
# --- 3. exact family through Kasner (stated in the external repository), rational form in (q,r), q=eta^2
q_,r_,s,z=sp.symbols('q r s z',positive=True); ep=sp.symbols('ep',positive=True)
Gm=q_**2+ep**2*r_**4; H=q_+ep**2*r_**2; A=ep*r_**2*q_*(r_**2-q_)/H
# eta=sqrt q, phi = s + ep*log(eta)
J=sp.Matrix([[1/(2*sp.sqrt(q_)),0,0,0],[0,1,0,0],[0,0,1,0],[ep/(2*q_),0,0,1]]) # d(eta,r,z,phi)/d(q,r,z,s)
th=sp.Matrix([0,0,1,A]); dp=sp.Matrix([0,0,0,1])
gm=Gm*sp.diag(-1,1,0,0)+(H/Gm)*th*th.T+(r_**2*q_*Gm/H)*dp*dp.T
gq=(J.T*gm*J).applyfunc(lambda f: sp.factor(sp.simplify(f)))
print('family in (q,r,z,s):',gq.tolist()); print('det',sp.factor(gq.det()),' at q=0:',gq.subs(q_,0).applyfunc(sp.simplify).tolist())
XX=[q_,r_,z,s]; Kq=[R(2,3)*q_,r_/3,R(4,3)*z,-ep/3]
print('L_K g=2g:',(lie(Kq,gq,XX)-2*gq).applyfunc(sp.simplify)==sp.zeros(4))
Rm,ric=curv(gq,XX)
for pt in ({q_:R(3,7),r_:R(5,4),ep:R(1,3)},{q_:R(-1,50),r_:R(6,5),ep:R(2,5)}):
    print('Ric at rational point (exact):',ric.subs(pt).applyfunc(sp.nsimplify)==sp.zeros(4))
