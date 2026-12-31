# Independent check of F(eps,c). Polynomials in (r,x,y,e,c,u) with u=1/D as an extra generator; at the end u is cleared exactly.
from sympy import ring, QQ
import sympy as sp, random
R,r,x,y,e,c,u=ring("r,x,y,e,c,u",QQ); V=[r,x,y]; R4=range(4)
S=(e+c)*x**2+(e-c)*y**2; D=r**2+S**2; F=r+e*S
def d(f,i):
    f=R(f); return R(0) if i==3 else f.diff(V[i])-f.diff(u)*u**2*D.diff(V[i])
def zero(f):  # f(u=1/D)==0 ?
    f=R(f); 
    if f==0: return True
    n=max(m[5] for m in f.itermonoms()); parts={}
    for m,cf in f.iterterms(): parts.setdefault(m[5],R(0)); parts[m[5]]+=R({m[:5]+(0,):cf})
    return sum((p*D**(n-k) for k,p in parts.items()),R(0))==0
W=[R(1),-d(S,2),d(S,1),R(0)]; By=-4*((e+c)*x**3/3+(e-c)*x*y**2); B=[R(0),R(0),By,R(1)]; assert d(By,1)==-4*S
g=[[(W[i]*B[j]+W[j]*B[i])/2+F*u*B[i]*B[j]+(D if i==j and i in(1,2) else 0) for j in R4] for i in R4]
er=[1,0,0,0]; es=[0,0,0,1]; ex=[-W[1],R(1),R(0),R(0)]; ey=[-W[2],R(0),R(1),-By]
G=[[R(2*es[i]*er[j]+2*es[j]*er[i])-4*F*u*er[i]*er[j]+(ex[i]*ex[j]+ey[i]*ey[j])*u for j in R4] for i in R4]
print("inverse:",all(zero(sum(g[i][k]*G[k][j] for k in R4)-(1 if i==j else 0)) for i in R4 for j in R4),flush=True)
dg=[[[d(g[i][j],k) for k in R4] for j in R4] for i in R4]
Gam=[[[sum(G[a][m]*(dg[m][b][k]+dg[m][k][b]-dg[b][k][m]) for m in R4)*QQ(1,2) for k in R4] for b in R4] for a in R4]
print("Gamma^a_ab=d_b log D:",all(zero(sum(Gam[a][a][b] for a in R4)-d(D,b)*u) for b in R4),flush=True)
bad=[(b,k) for b in R4 for k in range(b,4) if not zero(sum(d(Gam[a][b][k],a) for a in R4)-d(d(D,b)*u,k)+sum(d(D,a)*u*Gam[a][b][k] for a in R4)-sum(Gam[a][m][k]*Gam[m][b][a] for a in R4 for m in R4))]
print("Ricci components not identically zero in (r,x,y,eps,c):",bad,flush=True)
w=[2,1,1,4]; print("L_K g=2g:",all(zero(sum((QQ(w[k],3)*V[k]*dg[i][j][k] for k in range(3)),R(0))+QQ(w[i]+w[j],3)*g[i][j]-2*g[i][j]) for i in R4 for j in R4))
gi=lambda f,h: sum(G[i][j]*d(f,i)*d(h,j) for i in R4 for j in R4)
print("D g(dS,dS)=|grad S|^2:",zero(D*gi(S,S)-d(S,1)**2-d(S,2)**2))
P1=d(S,1)**2+d(S,2)**2; P2=(d(S,1)*d(P1,1)+d(S,2)*d(P1,2))/2
print("D g(dS,dP1)=grad S.grad P1:",zero(D*gi(S,P1)-2*P2),"; P2-4 eps P1+8(eps^2-c^2)S =",P2-4*e*P1+8*(e**2-c**2)*S,flush=True)
# Kretschmann at exact points
Q=sp.Rational
for p in [(1,0,0,2,Q(1,2)),(Q(1,2),Q(1,3),Q(2,5),2,Q(1,2)),(Q(-1,3),1,Q(1,7),2,1),(Q(2,3),Q(1,2),Q(-3,4),5,3)]:
    q=[QQ(sp.Rational(v).p,sp.Rational(v).q) for v in p]; Dv=q[0]**2+((q[3]+q[4])*q[1]**2+(q[3]-q[4])*q[2]**2)**2; pt=list(zip(R.gens,q+[1/Dv]))
    E=lambda f:R(f).evaluate(pt)
    ga=[[E(g[i][j]) for j in R4] for i in R4]; Gi=[[E(G[i][j]) for j in R4] for i in R4]; Gn=[[[E(Gam[a][b][k]) for k in R4] for b in R4] for a in R4]
    dG=[[[[E(d(Gam[a][b][k],l)) for l in R4] for k in R4] for b in R4] for a in R4]
    up=[[[[dG[a][b][l][k]-dG[a][b][k][l]+sum(Gn[a][k][m]*Gn[m][b][l]-Gn[a][l][m]*Gn[m][b][k] for m in R4) for l in R4] for k in R4] for b in R4] for a in R4]
    # R^{a b}_{k l}
    M=[[[[sum(Gi[b][m]*up[a][m][k][l] for m in R4) for l in R4] for k in R4] for b in R4] for a in R4]
    kr=sum(M[a][b][k][l]*M[k][l][a][b] for a in R4 for b in R4 for k in R4 for l in R4)
    rr,xx,yy,ee,cc=map(sp.Rational,p); s=(ee+cc)*xx**2+(ee-cc)*yy**2; form=192*sp.re(sp.expand((1+sp.I*ee)**2*(rr-sp.I*s)**6))/(rr**2+s**2)**6
    print("point",p,"Kretschmann=192Re[(1+ie)^2/(r+iS)^6]:",sp.simplify(Q(int(kr.numerator),int(kr.denominator))-form)==0,flush=True)
