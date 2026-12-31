"""h = -2 w g + xi.W + W.xi with dW = 2s *dxi, dw = s' i_xi *dxi: linearised Ricci at random points (60 digits).
Backgrounds: F(eps,c) with xi=d_sigma, Kerr with xi=d_t. Also d(i_K *dK)=2 *dK for the homothety."""
import mpmath as mp, sympy as sp, itertools, random
mp.mp.dps=60; random.seed(1)
def setup(g,X,xi):
    N=4; gi=g.inv(); det=sp.factor(g.det()); vol=sp.sqrt(-det)
    lo=[sum(g[a,b]*xi[b] for b in range(N)) for a in range(N)]
    F=sp.Matrix(N,N,lambda a,b:sp.diff(lo[b],X[a])-sp.diff(lo[a],X[b]))
    Fu=gi*F*gi.T
    S=sp.Matrix(N,N,lambda a,b:vol*sum(sp.LeviCivita(a,b,c,d)*Fu[c,d] for c in range(N) for d in range(N))/2)
    lam=[sum(xi[a]*S[a,b] for a in range(N)) for b in range(N)]
    return lo,S,lam
def jets(expr,X,p):
    f=lambda e:mp.mpf(sp.N(e.subs(p),70)) if e!=0 else mp.mpf(0)
    expr=sp.sympify(expr); d1=[sp.diff(expr,v) for v in X]
    return f(expr),[f(e) for e in d1],[[f(sp.diff(e,v)) for v in X] for e in d1]
def ricci(J):
    N=4; g=mp.matrix(N,N); 
    for a in range(N):
        for b in range(N): g[a,b]=J[a][b][0]
    gi=g**-1; dg=lambda a,b,c:J[a][b][1][c]; dd=lambda a,b,c,d:J[a][b][2][c][d]; I=range(N)
    C=[[[ (dg(l,j,k)+dg(l,k,j)-dg(j,k,l))/2 for k in I] for j in I] for l in I]
    G=[[[sum(gi[i,l]*C[l][j][k] for l in I) for k in I] for j in I] for i in I]
    def dG(i,j,k,m): return sum(gi[i,l]*(dd(l,j,k,m)+dd(l,k,j,m)-dd(j,k,l,m))/2 for l in I)-sum(gi[i,a]*dg(a,b,m)*G[b][j][k] for a in I for b in I)
    return [[sum(dG(a,b,e,a)-dG(a,b,a,e) for a in I)+sum(G[a][a][l]*G[l][b][e]-G[a][e][l]*G[l][b][a] for a in I for l in I) for e in I] for b in I]
def test(g,X,xi,w,p):
    lo,S,iS=setup(g,X,xi); I=range(4)
    s0=None
    vals=[(jets(sp.diff(w,X[b]),X,p)[0],jets(iS[b],X,p)[0]) for b in I]
    sg=[1 if abs(a-b)<1e-40 else -1 if abs(a+b)<1e-40 else None for a,b in vals if abs(a)>1e-30]
    gj=[[jets(g[a,b],X,p) for b in I] for a in I]; lj=[jets(l,X,p) for l in lo]; wj=jets(w,X,p); Sj=[[jets(S[a,b],X,p) for b in I] for a in I]
    # Poincare homotopy: W_b = 1/2 y^a S_ab + 1/3 y^a y^c d_c S_ab
    W=lambda s:[(mp.mpf(0),[s*Sj[c][b][0]/2 for c in I],[[s*(Sj[c][b][1][d]+Sj[d][b][1][c])/3 for d in I] for c in I]) for b in I]
    mul=lambda A,B:(A[0]*B[0],[A[0]*B[1][c]+A[1][c]*B[0] for c in I],[[A[0]*B[2][c][d]+A[1][c]*B[1][d]+A[1][d]*B[1][c]+A[2][c][d]*B[0] for d in I] for c in I])
    add=lambda *T:(sum(t[0] for t in T),[sum(t[1][c] for t in T) for c in I],[[sum(t[2][c][d] for t in T) for d in I] for c in I])
    sc=lambda a,A:(a*A[0],[a*q for q in A[1]],[[a*q for q in r] for r in A[2]])
    out={}
    for s in (2,-2):
        Wj=W(s); h=[[add(sc(-2,mul(wj,gj[a][b])),mul(lj[a],Wj[b]),mul(lj[b],Wj[a])) for b in I] for a in I]
        e=mp.mpf(10)**-20
        P=ricci([[add(gj[a][b],sc(e,h[a][b])) for b in I] for a in I]); M=ricci([[add(gj[a][b],sc(-e,h[a][b])) for b in I] for a in I])
        out[s]=mp.nstr(max(abs(P[a][b]-M[a][b])/(2*e) for a in I for b in I),3)
    return 'dw=sign*i_xi*dxi, signs',set(sg),'max|linRic| for dW=(+2,-2)*dxi:',out
x,y,r,s=X=sp.symbols('x y r s',real=True)
eps,c=sp.Integer(2),sp.Rational(1,2); S0=eps*(x**2+y**2)+c*(x**2-y**2); D=r**2+S0**2
e1=sp.symbols('dx dy dr ds')
def met(form):
    form=sp.expand(form); return sp.Matrix(4,4,lambda a,b:sp.together(sp.diff(form,e1[a],e1[b])/2))
dx,dy,dr,ds=e1
Wf=-(sp.diff(S0,y)*dx-sp.diff(S0,x)*dy); Sint=-4*sp.integrate(S0,(x,0,x)); B=Sint*dy
gF=met(D*(dx**2+dy**2)+(ds+B)*(dr+Wf)+(r+eps*S0)/D*(ds+B)**2)
P=[{x:sp.Rational(random.randint(1,9),7),y:sp.Rational(random.randint(1,9),5),r:sp.Rational(random.randint(1,9),4),s:sp.Rational(1,3)} for _ in range(2)]
for p in P:
    J=[[jets(gF[a,b],X,p) for b in range(4)] for a in range(4)]; print('F: |Ric|',mp.nstr(max(abs(v) for q in ricci(J) for v in q),3))
    print('F',test(gF,X,[0,0,0,1],(eps*r-S0)/D,p))
# homothety with L_K g=2g; B above is not K-invariant gauge? checked directly
K=[x/3,y/3,2*r/3,4*s/3]; I=range(4)
LK=sp.Matrix(4,4,lambda a,b:sum(K[q]*sp.diff(gF[a,b],X[q])+gF[q,b]*sp.diff(K[q],X[a])+gF[a,q]*sp.diff(K[q],X[b]) for q in I)-2*gF[a,b])
print('L_Kg-2g',max(abs(sp.N(LK[a,b].subs(P[0]),30)) for a in I for b in I))
lo,SK,iK=setup(gF,X,K); 
print('d(i_K*dK) -+ 2*dK:',[max(abs(sp.N((sp.diff(iK[b],X[a])-sp.diff(iK[a],X[b])-q*SK[a,b]).subs(P[0]),40)) for a in I for b in I) for q in (2,-2)],' |*dK|',max(abs(sp.N(SK[a,b].subs(P[0]),8)) for a in I for b in I))
# Kerr
T,rr,th,ph=Y=sp.symbols('T rr th ph',positive=True); m,a=sp.Integer(1),sp.Rational(3,5); u=sp.symbols('u',positive=True) # u=cos th
Yy=(T,rr,u,ph); Sg=rr**2+a**2*u**2; De=rr**2-2*m*rr+a**2
dT,dR,dU,dP=e1
form=-(1-2*m*rr/Sg)*dT**2-4*m*a*rr*(1-u**2)/Sg*dT*dP+Sg/De*dR**2+Sg/(1-u**2)*dU**2+(rr**2+a**2+2*m*a**2*rr*(1-u**2)/Sg)*(1-u**2)*dP**2
gK=met(form); w=sp.simplify(2*m*a*u/Sg)
print('Kerr',test(gK,Yy,[1,0,0,0],w,{T:sp.Rational(1,3),rr:sp.Rational(17,5),u:sp.Rational(2,7),ph:sp.Rational(1,2)}))
