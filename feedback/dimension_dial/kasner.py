"""D-dim Kasner p1=-(D-3)/(D-1), others 2/(D-1): exact metric with t^{2p1}(dx+n y dz)^2; Ricci at order n must vanish; rate 2/(D-1). Control D=4: 2/3."""
import sympy as sp
def ricci(g,X):
    N=len(X); gi=g.inv(); d=sp.diff
    G=[[[sp.simplify(sum(gi[i,l]*(d(g[l,j],X[k])+d(g[l,k],X[j])-d(g[j,k],X[l])) for l in range(N))/2) for k in range(N)] for j in range(N)] for i in range(N)]
    return sp.Matrix(N,N,lambda j,k:sum(d(G[i][j][k],X[i])-d(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(N)) for i in range(N)))
n=sp.symbols('n')
for D in (4,5,6):
    X=sp.symbols('t x y z w1 w2',positive=True)[:D]; t,x,y,z=X[:4]; p1=sp.Rational(-(D-3),D-1); p2=sp.Rational(2,D-1)
    g=sp.diag(-1,*[t**(2*(p1 if i==0 else p2)) for i in range(D-1)]); g[1,3]=g[3,1]=t**(2*p1)*n*y; g[3,3]+=t**(2*p1)*n**2*y**2
    R=ricci(g,X); R0=sp.simplify(R.subs(n,0)); R1=sp.simplify(sp.diff(R,n).subs(n,0)); R2=sp.simplify(sp.diff(R,n,2).subs(n,0))
    fr=sp.simplify(t**(2*p1)*t**(1-p2)/(t**p1*t**p2))   # frame size at homothetic position y~t^{1-p2}
    print(D,'Ric0=0',R0==sp.zeros(D),'Ric1=0',R1==sp.zeros(D),'Ric2=0',R2==sp.zeros(D),'frame size ~',fr,' rate',p2)
A,s=sp.symbols('A s'); # Ehlers: lambda'=lam/(1+n^2 lam^2) is even in n -> amplitude A=n*lam obeys A'=(2/3)A exactly, no A^2 term
