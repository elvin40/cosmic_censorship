# Linearized gravity under J(x) = -x/(x.x). Is Omega^w J*K again a linearized Weyl field?  exact rationals.
import sympy as sp, itertools, random
from sympy import Rational as Q
random.seed(1)
def run(D):
    x=sp.symbols('x0:%d'%D); eta=[-1]+[1]*(D-1)
    dot=lambda a,b: sum(eta[i]*a[i]*b[i] for i in range(D))
    # covectors: null k, transverse trace-free polarization e1e2+e2e1 on two spacelike unit covectors orthogonal to k
    # k=(5,3,4,0..), e1=(0,4/5,-3/5,0..)+c k, e2=(0,0,0,1,0..)
    k=[Q(5),Q(3),Q(4)]+[Q(0)]*(D-3)
    e1=[Q(0),Q(4,5),Q(-3,5)]+[Q(0)]*(D-3); e2=[Q(0)]*3+[Q(1)]+[Q(0)]*(D-4)
    P={}
    b1=lambda a,b:k[a]*e1[b]-k[b]*e1[a]
    b2=lambda a,b:k[a]*e2[b]-k[b]*e2[a]
    s=dot(x,x); y=[-xi/s for xi in x]
    ky=sum(k[i]*y[i] for i in range(D)); f=ky**3
    Jm=[[sp.diff(y[i],x[j]) for j in range(D)] for i in range(D)]
    # pullback of the two-forms b1,b2 (only constant coefficients, f(k.y))
    def pb(b): return [[sum(b(i,j)*Jm[i][a]*Jm[j][c] for i in range(3+1) for j in range(4) if b(i,j)!=0) for c in range(D)] for a in range(D)]
    B1,B2=pb(b1),pb(b2)
    w=sp.symbols('w'); pt={x[i]:Q(random.randint(-9,9),7)+Q(1,3)*i for i in range(D)}
    sgn=sp.sign(s.subs(pt)); Om=(sgn*s)   # |x.x| = Omega^{-1}
    # value and gradient at pt
    val=lambda e: e.subs(pt)
    V1=[[val(B1[a][c]) for c in range(D)] for a in range(D)]; V2=[[val(B2[a][c]) for c in range(D)] for a in range(D)]
    G1=[[[val(sp.diff(B1[a][c],x[e])) for c in range(D)] for a in range(D)] for e in range(D)]
    G2=[[[val(sp.diff(B2[a][c],x[e])) for c in range(D)] for a in range(D)] for e in range(D)]
    f0=val(f); fg=[val(sp.diff(f,x[e])) for e in range(D)]
    lo=[val(sp.diff(sp.log(Om),x[e])) for e in range(D)]          # d log Omega = -lo
    R=lambda a,b,c,d:f0*(V1[a][b]*V2[c][d]+V2[a][b]*V1[c][d])
    def dR(e,a,b,c,d):
        return fg[e]*(V1[a][b]*V2[c][d]+V2[a][b]*V1[c][d])+f0*(G1[e][a][b]*V2[c][d]+V1[a][b]*G2[e][c][d]+G2[e][a][b]*V1[c][d]+V2[a][b]*G1[e][c][d])-w*lo[e]*R(a,b,c,d)
    div=set(); bia=set()
    for b,c,d in itertools.product(range(D),repeat=3):
        div.add(sp.expand(sum(eta[a]*dR(a,a,b,c,d) for a in range(D))))
    for e,a,b in itertools.combinations(range(D),3):
        for c,d in itertools.combinations(range(D),2):
            bia.add(sp.expand(dR(e,a,b,c,d)+dR(a,b,e,c,d)+dR(b,e,a,c,d)))
    sol=lambda S:[sp.solve(z,w) if z.has(w) else ('nonzero const' if z!=0 else 'zero') for z in S]
    print('D =',D,'| div roots',set(map(str,sol(div))),'| Bianchi roots',set(map(str,sol(bia))))
for D in (4,5,6): run(D)
# scalar: r*phi invariant and weight
