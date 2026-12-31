"""Claim 1, from scratch. Bondi metric ds^2=-g^2(1-mu)du^2-2g du dr+r^2 dO, g=e^beta, mu=2m/r.
(a) Ricci tensor computed here; checks the four field equations Ric=2 dphi dphi. (b) jets with all mixed derivatives eliminated;
background and Bondi-gauge perturbation (f,n,b)=(dphi,dm,dbeta); residual of div(Z grad X), X=f-n/(r^2 A). (c) gauge: X[Lie_xi]=0."""
import sympy as sp
u,r,th,ps=sp.symbols('u r theta psi',positive=True); be=sp.Function('be')(u,r);m=sp.Function('m')(u,r);ph=sp.Function('ph')(u,r)
x=[u,r,th,ps]; g=sp.zeros(4); G=sp.exp(be); g[0,0]=-G**2*(1-2*m/r); g[0,1]=g[1,0]=-G; g[2,2]=r**2; g[3,3]=r**2*sp.sin(th)**2; gi=g.inv().applyfunc(sp.simplify)
Ga=[[[sum(gi[a,d]*(g[d,b].diff(x[c])+g[d,c].diff(x[b])-g[b,c].diff(x[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
Ric=lambda b,c:sp.simplify(sum(Ga[a][b][c].diff(x[a])-Ga[a][b][a].diff(x[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in range(4)) for a in range(4)))
F1=1-2*m/r; br=r*ph.diff(r)**2; mr=F1*r**2*ph.diff(r)**2/2; mu_=r**2*(F1*ph.diff(r)*ph.diff(u)-sp.exp(-be)*ph.diff(u)**2)
# wave: d_r(r^2 g(1-mu) phi_r)-d_u(r^2 phi_r)-d_r(r^2 phi_u)=0
phur=(sp.diff(r**2*G*F1*ph.diff(r),r)-2*r*ph.diff(u))/(2*r**2)
def red(e):
    for _ in range(4):
        e=e.doit()
        for a,b in ((be.diff(u,r),br.diff(u)),(be.diff(r,2),br.diff(r)),(m.diff(u,r),mr.diff(u)),(m.diff(r,2),mr.diff(r)),(m.diff(u,2),mu_.diff(u)),(be.diff(r),br),(m.diff(r),mr),(m.diff(u),mu_),(ph.diff(u,r),phur)): e=e.subs(a,b)
    return sp.simplify(e.doit())
for b,c in ((0,0),(0,1),(1,1),(2,2)): print('Ric_%d%d - 2 phi_a phi_b = 0:'%(b,c),red(Ric(b,c)-2*ph.diff(x[b])*ph.diff(x[c]))==0,flush=True)
# (b) jets. symbols: P[i]=d_u^i phi (i>=0), Q[j]=d_r^j phi, m0, b0, B[i]=d_u^i beta ; same for perturbation via epsilon-linear part
e=sp.symbols('e'); R=sp.symbols('r',positive=True)
P=sp.symbols('P0:5');Q=sp.symbols('Q0:6');M=sp.Symbol('M');B=sp.symbols('B0:4'); p=sp.symbols('p0:5');q=sp.symbols('q0:6');n=sp.Symbol('n');b=sp.symbols('b0:4')
FF=lambda M:1-2*M/R; vals=dict(); 
def eqs(P1,Q1,Q2,M,B0): 
    f=FF(M); br=R*Q1**2; mr=f*R**2*Q1**2/2; mu=R**2*(f*Q1*P1-sp.exp(-B0)*P1**2); fr=-2*mr/R+2*M/R**2; g=sp.exp(B0)
    pur=((2*R*g*f*Q1+R**2*g*(br*f*Q1+fr*Q1+f*Q2))-2*R*P1)/(2*R**2); return br,mr,mu,pur
lin=lambda E:E.subs({**{a:a+e*c for a,c in zip(P+Q+B+(M,),p+q+b+(n,))}},simultaneous=True).diff(e).subs(e,0)
br,mr,mu,pur=eqs(P[1],Q[1],Q[2],M,B[0]); 
# total derivatives on expressions in jets; mixed derivatives by recursion
dru={P[0]:Q[1],M:mr,B[0]:br,n:lin(mr),b[0]:lin(br),p[0]:q[1],R:sp.Integer(1)}
duu={P[0]:P[1],Q[0]:P[1],M:mu,B[0]:B[1],n:lin(mu),b[0]:b[1],p[0]:p[1],q[0]:p[1]}
for j in range(1,5): dru[Q[j]]=Q[j+1];dru[q[j]]=q[j+1]
for i in range(1,4): duu[P[i]]=P[i+1];duu[p[i]]=p[i+1];
for i in range(1,3): duu[B[i]]=B[i+1];duu[b[i]]=b[i+1]
D=lambda E,d:sum(E.diff(s)*v for s,v in d.items())
dru[P[1]]=pur;dru[p[1]]=lin(pur); duu[Q[1]]=pur;duu[q[1]]=lin(pur)
dru[B[1]]=D(br,duu);dru[b[1]]=D(lin(br),duu)
for j in (2,3): duu[Q[j]]=D(duu[Q[j-1]],dru);duu[q[j]]=D(duu[q[j-1]],dru)
dru[P[2]]=D(pur,duu);dru[p[2]]=D(lin(pur),duu)
f=FF(M);g=sp.exp(B[0]);A=f*Q[1]-P[1]/g; N=f; BB=f*Q[1]**2-2*P[1]*Q[1]/g; Z=R**2*A**2/(A**2-N*BB)
import random; random.seed(1)
def test(Z,A,X):
    Xr=D(X,dru);Xu=D(X,duu); res=-D(Z*Xr,duu)+D(Z*(g*f*Xr-Xu),dru); sc=D(Z*Xr,duu); o=[]
    for _ in range(3):
        v={s:sp.Rational(random.randint(-99,99),37) for s in P+Q+p+q+b+B+(n,)}; v[M]=sp.Rational(3,17);v[R]=sp.Rational(19,13);v[B[0]]=sp.log(sp.Rational(7,5)); a=[sp.nsimplify(sp.powsimp(t.subs(v))) for t in (res,sc)]; o.append((sp.simplify(a[0]),float(a[1])))
    return o
X=p[0]-n/(R**2*A)
print('A^2-NB = phi_u^2/g^2:',sp.simplify(A**2-N*BB-P[1]**2/g**2)==0)
print('mass gradient m_u=r^2 A phi_u:',sp.simplify(mu-R**2*A*P[1])==0,' m_r=r^2(A phi_r-B/2):',sp.simplify(mr-R**2*(A*Q[1]-BB/2))==0)
print('residual of div(Z grad X), exact rational jets (residual, size of one term):',test(Z,A,X),flush=True)
print('control Z/r:',[float(t[0]) for t in test(Z/R,A,X)]); print('control X=dphi:',[float(t[0]) for t in test(Z,A,p[0])])
# (c) the Bondi residual gauge u->u+a(u): dphi=a phi_u, dm=a m_u => X = a(phi_u-m_u/(r^2A)) = 0
print('gauge u->u+a(u): X/a =',sp.simplify(P[1]-mu/(R**2*A)))
