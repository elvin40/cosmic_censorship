"""Independent symbolic checks: gauge fields on Kasner, threshold orders at radial points, F(eps,c), odd sector of Kasner (-1,2,2)/3."""
import sympy as sp
t,x,y,z=X=sp.symbols('t x y z',positive=True); u,a=sp.symbols('u a',real=True)
def geom(g):
    gi=g.inv(); G=[[[sp.simplify(sum(gi[i,d]*(g[d,b].diff(X[c])+g[d,c].diff(X[b])-g[b,c].diff(X[d])) for d in range(4))/2) for c in range(4)] for b in range(4)] for i in range(4)]
    return gi,G
def boxV(V,g,gi,G):   # (nabla^b nabla_b V)^a, from scratch, no use of L_V g
    D=[[V[i].diff(X[b])+sum(G[i][b][c]*V[c] for c in range(4)) for b in range(4)] for i in range(4)]
    o=[]
    for i in range(4):
        o.append(sp.simplify(sum(gi[b,b]*(D[i][b].diff(X[b])+sum(G[i][b][c]*D[c][b]-G[c][b][b]*D[i][c] for c in range(4))) for b in range(4))))
    return o
def lie(V,g): return sp.Matrix(4,4,lambda i,j: sp.simplify(sum(V[c]*g[i,j].diff(X[c])+g[c,j]*V[c].diff(X[i])+g[i,c]*V[c].diff(X[j]) for c in range(4))))
Du=1+u+u*u
for lab,p in (('u=1',[sp.Rational(-1,3),sp.Rational(2,3),sp.Rational(2,3)]),('u',[-u/Du,(1+u)/Du,u*(1+u)/Du])):
    g=sp.diag(-1,*[t**(2*q) for q in p]); gi,G=geom(g); K=[t]+[(1-q)*s for q,s in zip(p,X[1:])]
    F={'t^(-2p3)d_z':[0,0,0,t**(-2*p[2])],'z d_x':[0,z,0,0],'d_t':[1,0,0,0],'t^(-1)d_t':[1/t,0,0,0],'t d_t':[t,0,0,0],
       '(t^2+1)/(2t) d_t':[(t*t+1)/(2*t),0,0,0]}
    for n,V in F.items():
        V=[sp.sympify(v) for v in V]; i=[j for j in range(4) if V[j]!=0][0]
        br=sum(K[b]*V[i].diff(X[b])-V[b]*K[i].diff(X[b]) for b in range(4)); lam=sp.factor(sp.simplify(-br/V[i]))
        print(lab,f'{n:20s} Box V =',boxV(V,g,gi,G),' rate',lam,' isometry',lie(V,g)==sp.zeros(4))
# --- threshold order at the radial points of P_rho=(rho+E)^2-Delta, E=sum c_i y_i d_i (scalar wave, u=t^{-rho}v(x_i/t^{c_i}))
c1,c2,c3,r,al=sp.symbols('c1 c2 c3 rho alpha'); c=(c1,c2,c3); Y=sp.symbols('y1:4'); q=sum(c)
v=sp.Function('v')(*Y); w=sp.Function('w')(*Y)
E=lambda f:sum(ci*yi*f.diff(yi) for ci,yi in zip(c,Y))
P=lambda R,f: E(E(f))+2*R*E(f)+R*R*f-sum(f.diff(yi,2) for yi in Y)
# formal transpose of E is -(E+q): so P_rho^T = P_{q-rho}
cur=sp.expand(w*P(r,v)-v*P(q-r,w))
div=0
for i,(ci,yi) in enumerate(zip(c,Y)):
    J=ci*yi*(w*E(v)-v*E(w)+(2*r-q)*v*w)-(w*v.diff(yi)-v*w.diff(yi)); div+=J.diff(yi)
print('w P_rho v - v P_{q-rho} w is a divergence:',sp.simplify(sp.expand(cur-div))==0,' so P_rho is formally self-adjoint at rho=q/2; q=sum c_i')
s=sp.symbols('s'); eta=sp.symbols('eta1:4')
p=-sum(ci*yi*e for ci,yi,e in zip(c,Y,eta))**2+sum(e*e for e in eta)
Hlog=[-p.diff(yi) for yi in Y][0]/eta[0]
pt={Y[0]:1/c1,Y[1]:0,Y[2]:0,eta[1]:0,eta[2]:0}
print('char:',sp.simplify(p.subs(pt)),' H log|eta| at radial point =',sp.simplify(Hlog.subs(pt)))
# commutator balance: (2k-1)*c1*eta1 + 2(rho-q/2)*eta1 = 0 with subprincipal part (1/2i)(P-P^*) = 2(rho-q/2)(c.y eta)
kk=sp.symbols('k'); print('threshold rate at generator i: rho =',sp.solve(sp.Eq((2*kk-1)*c1/1+2*(r-q/2),0),r),' (Kasner D=4: q=2)')
# exact plane symmetric check of the exponent
f=(1-c1*Y[0]); expo=sp.expand(sp.simplify((P(r,f**al)/f**(al-1)).subs(Y[0],1/c1-s))); print('indicial at y=1/c (function of y1 only): alpha in',[sp.simplify(k0) for k0 in sp.solve(sp.limit(expo,s,0),al)])
# --- F(eps,c): Re mu and mode
def Fam(e,cc):
    e,cc=map(sp.nsimplify,(e,cc)); R=sp.sqrt((sp.Rational(1,4)+e*e)**2-cc*cc*(1+e*e)); nu=sp.sqrt((R+sp.Rational(1,4)-e*e)/2) # nu=Re(mu)-1/2 for eps>=1/2
    k=2*nu; chk=sp.N((1-k*k)*(k*k+4*e*e)-4*cc*cc*(1+e*e),30); n=sp.symbols('n'); rts=sp.Poly(n**4-(sp.Rational(1,2)-2*e*e)*n**2+(sp.Rational(1,4)+e*e)**2-cc*cc*(1+e*e),n).nroots(n=20)
    kap=sp.N(sp.Rational(1,3)+1/(3*(nu+sp.Rational(1,2)))); lam=sp.N((1-k)/3)
    print(f'F({e},{cc}) k={sp.N(k,7)} (2.2) defect {sp.N(chk,3)}; Re nu roots {[str(sp.N(sp.re(q0),6)) for q0 in rts]}; kappa={sp.N(kap,6)} w(1)={sp.N((1+kap)/2,5)} zero at {sp.N(.5+1/(1-kap),5)} modes 2/3: k>{sp.N(.5+(1/sp.Integer(3))/(1-kap),5)}; {sp.N(lam,5)}: k>{sp.N(.5+(1-lam)/(1-kap),5)}')
for e,cc in (('2','0.5'),('5','0.8')): Fam(e,cc)
# --- odd sector of Kasner (-1,2,2)/3: h = 2(H0 dt + H1 dx) dy e^{ikz}
k,ep=sp.symbols('k epsilon'); H0=sp.Function('H0')(t,x); H1=sp.Function('H1')(t,x); ph=sp.exp(sp.I*k*z)
T=sp.Rational; g0=sp.diag(-1,t**T(-2,3),t**T(4,3),t**T(4,3)); g0i,G0=geom(g0); h=sp.zeros(4); h[0,2]=h[2,0]=H0*ph; h[1,2]=h[2,1]=H1*ph
def cov(Tn,G): # nabla_c T_ab
    return [[[Tn[a_,b].diff(X[c_])-sum(G[d][c_][a_]*Tn[d,b]+G[d][c_][b]*Tn[a_,d] for d in range(4)) for c_ in range(4)] for b in range(4)] for a_ in range(4)]
Dh=cov(h,G0); C=[[[sp.expand(g0i[a_,a_]*(Dh[a_][b][c_]+Dh[a_][c_][b]-Dh[b][c_][a_])/2) for c_ in range(4)] for b in range(4)] for a_ in range(4)]
def DC(a_,b,c_,d): # nabla_d C^a_bc
    return C[a_][b][c_].diff(X[d])+sum(G0[a_][d][e]*C[e][b][c_]-G0[e][d][b]*C[a_][e][c_]-G0[e][d][c_]*C[a_][b][e] for e in range(4))
Ric=lambda b,d: sp.simplify((sum(DC(a_,b,d,a_)-DC(a_,b,a_,d) for a_ in range(4)))/ph)
Rty,Rxy,Rzy=Ric(0,2),Ric(1,2),Ric(3,2)
r_=t**T(2,3); W=(H1/r_**2).diff(t)-(H0/r_**2).diff(x)
# delta R_{txyz} = g_{ta} (nabla_y C^a_{xz} - nabla_z C^a_{xy}) with lower first index, plus h_{ta}R^a_{xyz} (0 here)
dR=sp.simplify(g0[0,0]*(DC(0,1,3,2)-DC(0,1,2,3))/ph); print('delta R_{txyz} / W =',sp.simplify(dR/W))
sol=sp.solve([Rty,Rxy],[H0,H1],dict=True)
# Rty = A(t) W_x + k^2 B(t) H0 , Rxy similarly : solve for undifferentiated H0,H1 in terms of W
A0=sp.Function('Wf')(t,x)
sH0=sp.symbols('sH0'); 
b0=sp.simplify(Rty.coeff(k,2) if Rty.is_Add else sp.expand(Rty).coeff(k,2)); b0=sp.expand(Rty).coeff(k,2); b1=sp.expand(Rxy).coeff(k,2)
r0=sp.simplify(sp.expand(Rty)-k**2*b0); r1=sp.simplify(sp.expand(Rxy)-k**2*b1)
m0=sp.simplify(r0/W.diff(x)); print('Rty = m0 W_x + k^2 b0:',m0,'|',sp.simplify(b0))
m1,m2=sp.symbols('m1 m2'); al1=sp.symbols('al1'); 
# r1 = f(t) d_t( t^n W )
for n in [T(j,3) for j in range(-12,25)]:
    qf=sp.simplify(r1/(t**n*W).diff(t))
    if not qf.has(H1) and not qf.has(H0): print('Rxy = q d_t(t^n W)+k^2 b1: n=',n,' q=',qf,'|',sp.simplify(b1)); N_,Q_=n,qf
# closed equation for W
h0=-m0*A0.diff(x)/(k**2*sp.simplify(b0/H0)); h1=-Q_*(t**N_*A0).diff(t)/(k**2*sp.simplify(b1/H1))
eqW=sp.expand(sp.simplify(((h1/r_**2).diff(t)-(h0/r_**2).diff(x)-A0)*k**2)); print('equation for W: 0 =',eqW)
# master: Psi=r^m W; RW planar with 2M=(4/9) (r=t^{2/3}, |f|=(dr/dt)^2=4/(9r)), x scaled
Psi=sp.Function('Psi')(t,x)
for m in [T(j,2) for j in range(-12,13)]:
    e=sp.expand(eqW.subs(A0,Psi*r_**(-m)).doit()*r_**m); ctt=e.coeff(Psi.diff(t,2)); e=sp.expand(sp.simplify(e/ctt))
    # target: with r*: d/dr* = -(4/(9r)) d/dr = -(2/3) t^{-1/3} d/dt ... (dr/dt=2/3 t^{-1/3})
    dfac=T(4,9)/r_/(T(2,3)*t**T(-1,3)); tgt=dfac*(dfac*Psi.diff(t)).diff(t); lead=sp.expand(sp.simplify(tgt/dfac**2)); rest=sp.simplify(e-lead)
    if not rest.has(Psi.diff(t)): print('Psi = r^',m,'W;  Psi_{r*r*} + (',sp.simplify(sp.expand(rest*dfac**2)/1),')=0'); 
