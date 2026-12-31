import sympy as sp
from sympy import Rational as Q
def ricci(g,x,simp=lambda e:e):
    n=len(x); gi=g.inv()
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],x[c])+sp.diff(g[d,c],x[b])-sp.diff(g[b,c],x[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n,n,lambda b,c: simp(sum(sp.diff(G[a][b][c],x[a])-sp.diff(G[a][b][a],x[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n)))),G
# 1. modes on the cone over dr^2+a^2 dO_2+b^2 dO_2, Ric=-4h.  k = Hess f - f h, Delta f = 5 f.
t,r,e,s=sp.symbols('t r e s'); a,b,f=[sp.Function(n)(r) for n in 'abf']
a1,b1,f1=a.diff(r),b.diff(r),f.diff(r)
a2=a*(4+(1-a1**2)/a**2-2*a1*b1/(a*b)); b2=b*(4+(1-b1**2)/b**2-2*a1*b1/(a*b))
f2=5*f-2*(a1/a+b1/b)*f1
def red(E):
    for _ in range(5):
        for fn,rhs in ((a,a2),(b,b2),(f,f2)):
            for o in (4,3,2):
                E=E.subs(fn.diff(r,o),rhs.diff(r,o-2) if o>2 else rhs)
        E=E.doit()
    return E
A0,A1,B0,B1,F0,F1=sp.symbols('A0 A1 B0 B1 F0 F1')
def alg(E):
    E=red(sp.expand(E)); E=E.subs({a1:A1,b1:B1,f1:F1}).subs({a:A0,b:B0,f:F0}); return sp.together(E)
con=(1-A1**2)/A0**2+(1-B1**2)/B0**2-4*A1*B1/(A0*B0)+6
def zero(E):
    n=sp.numer(alg(E)); c=sp.numer(sp.together(con)); return sp.expand(sp.rem(sp.expand(n),sp.expand(c),F0) if False else sp.reduced(sp.expand(n),[sp.expand(c)],A1,B1,A0,B0,F0,F1)[1])
th,p,th2,p2=sp.symbols('th p th2 p2')
k=[f2-f,a1*f1/a-f,b1*f1/b-f]
print('trace k:',zero(k[0]+2*k[1]+2*k[2]))
# reduced Ricci for g=-dt^2+X^2 dr^2+R^2 dO+S^2 dO', linear in e
def redric(X2,R2,S2):
    g=sp.diag(-1,X2,R2,R2*sp.sin(th)**2,S2,S2*sp.sin(th2)**2); x=(t,r,th,p,th2,p2)
    n=6; gi=g.inv(); 
    lin=lambda E: sp.diff(E,e).subs(e,0)
    G=[[[sum(gi[A,d]*(sp.diff(g[d,B],x[c])+sp.diff(g[d,c],x[B])-sp.diff(g[B,c],x[d])) for d in (A,))/2 for c in range(n)] for B in range(n)] for A in range(n)]
    out=[]
    for (B,c) in ((0,0),(0,1),(1,1),(2,2),(4,4)):
        E=sum(sp.diff(G[A][B][c],x[A])-sp.diff(G[A][B][A],x[c])+sum(G[A][A][d]*G[d][B][c]-G[A][c][d]*G[d][B][A] for d in range(n)) for A in range(n))
        out.append((E.subs(e,0),lin(E)))
    return out
for sv in (-1,-3,-2):
    X2=t**2*(1+e*t**sv*k[0]);R2=t**2*a**2*(1+e*t**sv*k[1]);S2=t**2*b**2*(1+e*t**sv*k[2])
    res=redric(X2,R2,S2)
    pt={t:Q(3,2),th:Q(2,3),th2:Q(3,4)}
    vals=[]
    # rational-ish numeric check on the constraint surface
    import random
    random.seed(3); A0v,B0v,A1v=Q(6,5),Q(4,3),Q(7,4)
    B1v=max(sp.Poly(sp.numer(sp.together(con.subs({A0:A0v,B0:B0v,A1:A1v}))),B1).nroots(n=40))
    for bg,ln in res:
        for E in (bg,ln):
            E=E.doit(); v=alg(E).subs({A0:A0v,B0:B0v,A1:A1v,B1:B1v,F0:Q(5,4),F1:Q(9,7)}).subs(pt); vals.append(sp.N(v,15))
    print('s =',sv,'(bg, linear) pairs: ',[sp.N(v,3,chop=1e-20) for v in vals])
# 2. reduced system for g = e^{2T}(eps (dT+A)^2 + q): Kasner check
x,y,z=sp.symbols('x y z'); X=(t,x,y,z); pk=[Q(-1,3),Q(2,3),Q(2,3)]
g=sp.diag(-1,*[t**(2*pp) for pp in pk]); K=sp.Matrix([t,*[(1-pp)*c for pp,c in zip(pk,(x,y,z))]])
# invariant coordinates: T=log t, y_i = x_i t^{-(1-p_i)}; K=d_T. metric in (T,Y): rewrite, then rescale so |K|^2=eps
T=sp.Symbol('T',real=True); Y=sp.symbols('Y1:4',real=True)
sub={t:sp.exp(T),x:Y[0]*sp.exp(T*(1-pk[0])),y:Y[1]*sp.exp(T*(1-pk[1])),z:Y[2]*sp.exp(T*(1-pk[2]))}
C=(T,)+Y; old=[sub[c] for c in X]; J=sp.Matrix(4,4,lambda i,j:sp.diff(old[i],C[j]))
gn=(J.T*g.subs(sub)*J*sp.exp(-2*T)).applyfunc(lambda E:sp.powsimp(sp.expand(E),force=True))
assert not gn.has(T)
for eps,P0 in ((-1,{Y[0]:Q(1,5),Y[1]:Q(1,2),Y[2]:Q(1,3)}),(1,{Y[0]:Q(1,5),Y[1]:Q(5,1),Y[2]:Q(1,3)})):
    lam=eps*gn[0,0]; assert lam.subs(P0)>0
    # g=e^{2T}lam(eps(dT+A0)^2+q) ; new T'=T+log(lam)/2 -> A=A0-dlog(lam)/2
    At=sp.Matrix(3,1,lambda i,_:sp.together(gn[0,i+1]/gn[0,0])); Av=sp.Matrix(3,1,lambda i,_:sp.together(At[i]-sp.diff(lam,Y[i])/lam/2))
    q=sp.Matrix(3,3,lambda i,j:sp.together(gn[i+1,j+1]/lam-eps*At[i]*At[j]))
    F=sp.Matrix(3,3,lambda i,j:sp.together(sp.diff(Av[j],Y[i])-sp.diff(Av[i],Y[j])))
    Rq,G=ricci(q,Y); qi=q.inv(); n=2
    ev=lambda M:M.applyfunc(lambda E:sp.N(E.subs(P0),20)) if hasattr(M,'applyfunc') else sp.N(M.subs(P0),20)
    DA=sp.Matrix(3,3,lambda i,j:sp.diff(Av[j],Y[i])-sum(G[k][i][j]*Av[k] for k in range(3)))
    Fu=qi*F*qi.T; det=q.det()
    qv,qiv,Fv,AV,DAv=map(ev,(q,qi,F,Av,DA)); F2=sum((qiv*Fv*qiv.T)[i,j]*Fv[i,j] for i in range(3) for j in range(3)); A2=(AV.T*qiv*AV)[0]; dA=sum(qiv[i,j]*DAv[i,j] for i in range(3) for j in range(3))
    r1=dA-n*A2+Q(1,4)*eps*F2
    FF=Fv*qiv*Fv.T
    r3=ev(Rq)-(n*eps*qv+Q(1,4)*eps*F2*qv+Q(1,2)*eps*FF-n*((DAv+DAv.T)/2+AV*AV.T))
    sq=sp.sqrt(sp.Abs(det)); 
    # D_j F^{ij}, upper i
    Dv=sp.Matrix(3,1,lambda i,_:sum(sp.N(sp.diff(Fu[i,j],Y[j]).subs(P0),20)+sp.N((Fu[i,j]*sp.diff(det,Y[j])/det/2).subs(P0),20) for j in range(3)))
    r2=qv*Dv-(n*Fv*qiv*AV+2*n*eps*AV)
    print('Kasner eps',eps,'|A|^2=',sp.N(A2,5),'F^2=',sp.N(F2,5),'residuals',max(abs(v) for v in [r1,*r2,*r3]))
# 3. Bondi news under inversion
u=sp.Symbol('u',negative=True); ze=sp.Function('z')(u); Ic=sp.Function('I')(u) # I'=u^2 z'
N=-(u**3*ze.diff(u)-Ic); lhs=-u**2*sp.diff(N,u); lhs=lhs.subs(Ic.diff(u),u**2*ze.diff(u))
print('news check:',sp.simplify(lhs-u**4*sp.diff(u*ze,u,2)))
