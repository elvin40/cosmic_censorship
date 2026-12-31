"""Symbolic checks of the vacuum lifts. g4 = -a^2 dt^2 + c^2 dr^2 + R^2 dOmega^2, all functions of (t,r), otherwise arbitrary.
1. 4+1: e^{2phi/s3} g4 + e^{-4phi/s3} dy^2.  2. 5+1 on T^2: g4 + M, M in SL(2,R)/SO(2) (p,chi).  4. target metrics and curvatures."""
import sympy as S
t,r,th,ph=S.symbols('t r theta phi_',real=True); y=S.symbols('y1:5',real=True)
a,c,R,f,p,q=[S.Function(n)(t,r) for n in ('a','c','R','f','p','q')]
g4=S.diag(-a**2,c**2,R**2,R**2*S.sin(th)**2)
def ricci(g,X):
    n=len(X); gi=g.inv(); d=lambda e,i:S.diff(e,X[i])
    G=[[[sum(gi[i,l]*(d(g[l,j],k)+d(g[l,k],j)-d(g[j,k],l)) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    return S.Matrix(n,n,lambda j,k:sum(d(G[i][j][k],i)-d(G[i][j][i],k)+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n)))
X4=[t,r,th,ph]; Ric4=ricci(g4,X4); sq=a*c*R**2*S.sin(th); g4i=g4.inv()
box=lambda h:sum(S.diff(sq*g4i[i,i]*S.diff(h,X4[i]),X4[i]) for i in range(4))/sq
ip=lambda h,k:sum(g4i[i,i]*S.diff(h,X4[i])*S.diff(k,X4[i]) for i in range(4))
zero=lambda M:all(S.simplify(e)==0 for e in M)
s3=S.sqrt(3)
g5=S.diag(S.exp(2*f/s3)*g4,S.exp(-4*f/s3)); R5=ricci(g5,X4+[y[0]])
E=Ric4-S.Matrix(4,4,lambda i,j:2*S.diff(f,X4[i])*S.diff(f,X4[j]))-g4*box(f)/s3
print('1a. Ric5_mn = Ric4 - 2 dphi dphi - g4 box(phi)/sqrt3 :',zero(R5[:4,:4]-E)); print('1b. Ric5_yy = (2/sqrt3) e^{-6phi/sqrt3} box(phi) :',S.simplify(R5[4,4]-2/s3*S.exp(-6*f/s3)*box(f))==0,flush=True)
M=S.Matrix([[S.exp(p),S.exp(p)*q],[S.exp(p)*q,S.exp(-p)+S.exp(p)*q**2]]); g6=S.diag(g4,M); R6=ricci(g6,X4+list(y[:2]))
E=Ric4-S.Matrix(4,4,lambda i,j:(S.diff(p,X4[i])*S.diff(p,X4[j])+S.exp(2*p)*S.diff(q,X4[i])*S.diff(q,X4[j]))/2)
print('2a. Ric6_mn = Ric4 - (dp dp + e^{2p} dq dq)/2 :',zero(R6[:4,:4]-E),' mixed 0:',zero(R6[:4,4:]))
Wp=box(p)-S.exp(2*p)*ip(q,q); Wq=box(q)+2*ip(p,q); W=S.Matrix([[S.exp(p),S.exp(p)*q],[S.exp(p)*q,-S.exp(-p)+S.exp(p)*q**2]])*Wp+S.Matrix([[0,S.exp(p)],[S.exp(p),2*q*S.exp(p)]])*Wq
print('2b. Ric6_ab = -(1/2)*(wave-map equations of H^2) :',zero(R6[4:,4:]+W/2),flush=True)
# targets: Ric4 = 2G, G = tr(M^-1 dM)^2/8. Checked by exact differentiation and exact evaluation at rational points of e^P, e^F, T, H (6 points).
P,Q,F,T,H=S.symbols('P Q F T H',real=True); n=S.Matrix([S.sin(T)*S.cos(H),S.sin(T)*S.sin(H),S.cos(T)])
def Gt(M,u,want,pts):
    dM=[S.diff(M,x) for x in u]; ok=True
    for s in pts:
        Mi=M.subs(s).applyfunc(S.simplify).inv(); d=[(Mi*x.subs(s).applyfunc(S.simplify)) for x in dM]
        ok&=all(S.simplify((d[i]*d[j]).trace()/8-want.subs(s)[i,j].rewrite(S.exp))==0 for i in range(len(u)) for j in range(len(u)))
    return ok
an=[(S.atan(S.Rational(3,4)),S.atan(S.Rational(5,12))),(S.atan(S.Rational(12,5)),S.atan(S.Rational(4,3))),(S.atan(S.Rational(8,15)),S.pi-S.atan(S.Rational(3,4)))]
print('4a. SL(2,R)/SO(2): G=(dP^2+e^{2P}dQ^2)/4 :',Gt(S.Matrix([[S.exp(P),S.exp(P)*Q],[S.exp(P)*Q,S.exp(-P)+S.exp(P)*Q**2]]),[P,Q],S.diag(1,S.exp(2*P))/4,[{P:S.log(k),Q:q0} for k,q0 in ((2,1),(3,-2),(S.Rational(1,5),7))]),' K(G) = -4 since dP^2+e^{2P}dQ^2 has K=-1')
print('4b. SL(3,R)/SO(3) hedgehog: G=3/4 dP^2+sinh^2(3P/2)dOmega^2 :',Gt(S.exp(-P)*S.eye(3)+(S.exp(2*P)-S.exp(-P))*n*n.T,[P,T,H],S.diag(S.Rational(3,4),S.sinh(3*P/2)**2,S.sinh(3*P/2)**2*S.sin(T)**2),[{P:S.log(k),T:x,H:h} for k in (4,S.Rational(1,9)) for x,h in an]),flush=True)
C,Z=S.cosh(F),S.sinh(F); Re=S.Matrix([[C+Z*n[2],Z*n[0]],[Z*n[0],C-Z*n[2]]]); Im=S.Matrix([[0,-Z*n[1]],[Z*n[1],0]]); M4=S.Matrix(S.BlockMatrix([[Re,-Im],[Im,Re]]))
print('4c. H^3 in SL(4,R)/SO(4): G=(dF^2+sinh^2F dOmega^2)/2 :',Gt(M4,[F,T,H],S.diag(1,S.sinh(F)**2,S.sinh(F)**2*S.sin(T)**2)/2,[{F:S.log(k),T:x,H:h} for k in (2,5) for x,h in an]),flush=True)
# irreducible sl2 in sl(n): curvature -8/tr(H^2)
for k in (2,3,4,5): print('4d. H^2 from the irreducible SL(2) in SL(%d): K ='%k,S.Rational(-8,sum((k-1-2*j)**2 for j in range(k))),' kappa =',S.Rational(2,sum((k-1-2*j)**2 for j in range(k))))
