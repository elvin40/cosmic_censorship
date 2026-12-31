"""Off-shell check of (1.2) with drift and rotation on a nonround section: tracefree Ric_AB on N is proportional to LHS-RHS for ARBITRARY transversal data."""
import sympy as sp
T,r,th,ph=X=sp.symbols('T r theta phi'); D=sp.diff; R4=range(4); s=sp.sin(th); c=sp.cos(th); Q=sp.Rational
q0=1+c/3+c**2/5; h=[s*(1+c)/4,s**2*(1-c)/3]; a=2+c/3; b=s*(c+2)/5; cc=s**2*(1+c**2/4)
Yt=s*(1+c)/3; Yp=c+c**2/2; f=1+c/5
G=sp.Matrix([[1+r*a,r*b],[r*b,(s*f)**2+r*cc]]); Y=sp.Matrix([Yt,Yp]); GY=G*Y
g=sp.zeros(4); g[0,1]=g[1,0]=-1; g[0,0]=2*r*q0+(Y.T*GY)[0]
for i in range(2):
    g[0,2+i]=g[2+i,0]=r*h[i]-GY[i]
    for j in range(2): g[2+i,2+j]=G[i,j]
E=sp.exp(-2*T); pt={T:0,r:0,th:Q(11,10)}; N=lambda e: sp.N(sp.sympify(e).subs(pt),40); g=E*g
g0=g.applyfunc(N); I=g0.inv()
d=[[[N(D(g[i,j],X[k])) for k in R4] for j in R4] for i in R4]
dd=[[[[N(D(g[i,j],X[k],X[l])) for l in R4] for k in R4] for j in R4] for i in R4]
Gl=[[[(d[k][i][j]+d[k][j][i]-d[i][j][k])/2 for j in R4] for i in R4] for k in R4]
Gu=[[[sum(I[l,k]*Gl[k][i][j] for k in R4) for j in R4] for i in R4] for l in R4]
Rm=lambda A,B,C,F:(dd[A][F][B][C]+dd[B][C][A][F]-dd[A][C][B][F]-dd[B][F][A][C])/2+sum(g0[e,k]*(Gu[e][B][C]*Gu[k][A][F]-Gu[e][B][F]*Gu[k][A][C]) for e in R4 for k in R4)
Ric=lambda i,j:sum(I[k,l]*Rm(k,i,l,j) for k in R4 for l in R4)
gam=sp.diag(1,(s*f)**2); gin=gam.inv(); x2=(th,ph); Lb=[1,0,Yt,Yp]
# kappabar and zeta symbolically at r=0 (Lbar=d_T+Y, L=2d_r)
g0s=g.subs(r,0); gis=g0s.inv().applyfunc(sp.simplify)
Gs=lambda l,i,j: sum(gis[l,k]*(D(g[k,i],X[j])+D(g[k,j],X[i])-D(g[i,j],X[k])).subs(r,0) for k in R4)/2
acc=[sum(Lb[k]*D(sp.sympify(Lb[l]),X[k]) for k in R4)+sum(Gs(l,i,j)*Lb[i]*Lb[j] for i in R4 for j in R4) for l in R4]
kap=acc[0]; print('Lbar geodesic up to factor:',[sp.N(N(acc[i]-kap*Lb[i]),5) for i in R4])
zeta=[(sum(g0s[l,m]*2*Gs(l,2+A,1)*Lb[m] for l in R4 for m in R4)/2).subs(T,0) for A in range(2)]
Gm=[[[sum(gin[l,k]*(D(gam[k,i],x2[j])+D(gam[k,j],x2[i])-D(gam[i,j],x2[k])) for k in range(2))/2 for j in range(2)] for i in range(2)] for l in range(2)]
tf=lambda M:M-(gin*M).trace()/2*gam
LY=lambda M:sp.Matrix(2,2,lambda A,B:sum(Y[k]*D(M[A,B],x2[k])+M[k,B]*D(Y[k],x2[A])+M[A,k]*D(Y[k],x2[B]) for k in range(2)))
chi=sp.Matrix([[a,b],[b,cc]]); theta=(gin*chi).trace(); ch=tf(chi); hh=tf(LY(gam)/2); de=(gin*LY(gam)).trace()/2
cz=sp.Matrix(2,2,lambda A,B:D(zeta[A],x2[B])-sum(Gm[k][A][B]*zeta[k] for k in range(2))); ZZ=sp.Matrix(2,2,lambda A,B:2*zeta[A]*zeta[B])
S=tf(cz+cz.T)+tf(ZZ)-theta*hh/2
L=tf(LY(ch))-de*ch+(1+de/2+kap)*ch        # tf L_Y chihat - div Y chihat = nabla_Y chihat + curl Y J chihat
RR=sp.Matrix(2,2,lambda A,B:Ric(2+A,2+B)); gN=gam.applyfunc(N); RT=RR-(gN.inv()*RR).trace()/2*gN; F=(L-S).subs(T,0).applyfunc(N)
print('kappabar',sp.N(N(kap),8),'(LHS-RHS)',[sp.N(F[i],12) for i in(0,1,3)]); print('Ric tf',[sp.N(RT[i],12) for i in(0,1,3)]); print('ratios',[sp.N(RT[i]/F[i],15) for i in(0,1,3)])
