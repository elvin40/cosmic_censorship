"""Symbolic checks for KASNER_MODE.md. Run: ../.venv/bin/python checks.py"""
import sympy as sp, itertools
R=sp.Rational
def riem_ric(g,X):
    N=len(X); gi=g.inv(); d=sp.diff
    G=[[[sp.expand(sum(gi[i,l]*(d(g[l,j],X[k])+d(g[l,k],X[j])-d(g[j,k],X[l])) for l in range(N))/2) for k in range(N)] for j in range(N)] for i in range(N)]
    def Rm(a,b,c,e): return d(G[a][b][e],X[c])-d(G[a][b][c],X[e])+sum(G[a][c][l]*G[l][b][e]-G[a][e][l]*G[l][b][c] for l in range(N))
    return Rm,N
def ric(g,X):
    Rm,N=riem_ric(g,X); return sp.Matrix(N,N,lambda b,e:sum(Rm(a,b,a,e) for a in range(N)))
def linric(g,h,X):
    """exact linearised Ricci: d/de Ric(g+e h) at 0 through the first-order inverse"""
    N=len(X); gi=g.inv(); d=sp.diff
    Ch=lambda m:[[[ (d(m[l,j],X[k])+d(m[l,k],X[j])-d(m[j,k],X[l]))/2 for k in range(N)] for j in range(N)] for l in range(N)]
    C0,C1=Ch(g),Ch(h); hi=-gi*h*gi
    G=[[[sp.expand(sum(gi[i,l]*C0[l][j][k] for l in range(N))) for k in range(N)] for j in range(N)] for i in range(N)]
    D=[[[sp.expand(sum(gi[i,l]*C1[l][j][k]+hi[i,l]*C0[l][j][k] for l in range(N))) for k in range(N)] for j in range(N)] for i in range(N)]
    return sp.Matrix(N,N,lambda b,e:sp.simplify(sum(d(D[a][b][e],X[a])-d(D[a][b][a],X[e]) for a in range(N))
      +sum(D[a][a][l]*G[l][b][e]+G[a][a][l]*D[l][b][e]-D[a][e][l]*G[l][b][a]-G[a][e][l]*D[l][b][a] for a in range(N) for l in range(N))))
# 1. algebra-deformation mode, D=4,5,6 (symmetric exponents) and two unsymmetric D=4 members; rate = c_x-c_y-c_z
def mode(ps):
    D=len(ps)+1; X=sp.symbols('t x y z w1 w2',positive=True)[:D]; t,x,y,z=X[:4]
    g=sp.diag(-1,*[t**(2*p) for p in ps]); h=sp.zeros(D); h[1,3]=h[3,1]=t**(2*ps[0])*y
    L=linric(g,h,X)
    a=sp.symbols('a'); Rm,_=riem_ric(g+a*h,X)
    # R_{t x y z} (all down), first order
    low=sum((g+a*h)[0,m]*Rm(m,1,2,3) for m in range(D)); mag=sp.simplify(sp.diff(low,a).subs(a,0)); bg=sp.simplify(low.subs(a,0))
    c=[1-p for p in ps]
    return L==sp.zeros(D),'dR_txyz=',mag,'background',bg,'rate',c[0]-c[1]-c[2]
print('1',mode([R(-1,3),R(2,3),R(2,3)])); print('1',mode([R(-2,4),R(3,4),R(3,4),R(0)][:0] or [R(-1,2)]+[R(1,2)]*3)); print('1',mode([R(-3,5)]+[R(2,5)]*4))
print('1',mode([R(-2,7),R(3,7),R(6,7)]))
# 2. supported partner k = t^{-2/3} rho^2(eta^2-rho^2) dphi dx = t^{-2/3} (eta^2-y^2-z^2)(y dz - z dy) dx, eta=3t^{1/3}
t,x,y,z=X=sp.symbols('t x y z',positive=True); g=sp.diag(-1,t**R(-2,3),t**R(4,3),t**R(4,3)); f=9*t**R(2,3)-y**2-z**2
k=sp.zeros(4); k[1,3]=k[3,1]=t**R(-2,3)*f*y; k[1,2]=k[2,1]=-t**R(-2,3)*f*z
print('2 partner linRic=0',linric(g,k,X)==sp.zeros(4))
n=sp.Matrix([sp.diff(f,v) for v in X]); print('2 null on f=0:',sp.simplify((n.T*g.inv()*n)[0].subs(y,sp.sqrt(9*t**R(2,3)-z**2))))
gam=k.applyfunc(lambda e:sp.cancel(e/f)); print('2 gamma.n=',sp.simplify(gam*g.inv()*n).T,'trace',sp.simplify((g.inv()*gam).trace()))
e,r=sp.symbols('eta rho',positive=True); w1=e**-4; w2=e**-4*(e**2-r**2); epd=lambda w:sp.simplify(sp.diff(w,e,2)+5/e*sp.diff(w,e)-sp.diff(r*sp.diff(w,r),r)/r)
print('2 EPD residuals',epd(w1),epd(w2),' pairing',sp.simplify(sp.integrate(e**5*(w1*sp.diff(w2,e)-w2*sp.diff(w1,e))*2*sp.pi*r,(r,0,e))),' flux',sp.simplify(sp.integrate(e**5*sp.diff(w2,e)*2*sp.pi*r,(r,0,e))))
# 3. Kasner exponents: growth c_a-2c_b=c_b(R-2); vacuum  k1 k2 (R-1)^2 = k1 R^2+k2 ; no-growth examples
def ex(k1,k2):
    q=sp.symbols('q'); rs=[s for s in sp.solve(k1*k2*(q-1)**2-k1*q**2-k2,q) if s>1]; Rr=rs[0]; n_=k1+k2; cb=sp.nsimplify(sp.radsimp((n_-1)/(k1*Rr+k2))); a,b=1-Rr*cb,1-cb
    ps=[a]*k1+[b]*k2; cs=[Rr*cb]*min(k1,3)+[cb]*min(k2,3)
    top=max(sp.N(cs[k]-cs[i]-cs[j]) for i,j,k in itertools.permutations(range(len(cs)),3) )
    return dict(D=n_+1,R=sp.N(Rr,6),a=sp.N(a,6),b=sp.N(b,6),sum1=sp.simplify(k1*a+k2*b),sum2=sp.simplify(sp.expand(k1*a**2+k2*b**2)),top_rate=sp.N(top,6),N_exponent=sp.N(Rr if Rr>2 else Rr/(Rr-1),6))
for kk in ((1,2),(1,3),(2,8),(3,7),(21,28)): print('3',kk,ex(*kk))
# 3b. smooth N demands r_k=c_k/c_max=1/(2m), m>=2: enumerate (sum r)^2=(n-1) sum r^2
sol=[]
for k1 in range(1,7):
    for k2 in range(1,7):
        for ms in itertools.combinations_with_replacement(range(2,9),k2):
            rr=[R(1)]*k1+[R(1,2*m) for m in ms]
            if sum(rr)**2==(k1+k2-1)*sum(q*q for q in rr): sol.append((k1,ms))
print('3b smooth-N vacuum Kasner solutions',sol)
# 3c. log term at even exponent: E(1,B)=(7/2) int_0^1 u^2 sqrt(u^2+B^2) du for p=(-1/7)^21,(1/7)^28
u,B=sp.symbols('u B',positive=True); E=sp.simplify(sp.integrate(u**2*sp.sqrt(u**2+B**2),(u,0,1))); print('3c',E)
