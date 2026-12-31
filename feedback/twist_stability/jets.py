"""Exact truncated Taylor arithmetic (Fractions, 4 variables) and tensor calculus on it."""
from fractions import Fraction as Q
from itertools import product
R4=range(4); ORD=4
MON=sorted([m for m in product(range(ORD+1),repeat=4) if sum(m)<=ORD],key=sum)
class J:
    __slots__=('c','o')
    def __init__(s,c,o=ORD): s.c={m:v for m,v in c.items() if v and sum(m)<=o}; s.o=o
    def __add__(s,b):
        b=j(b); c=dict(s.c)
        for m,v in b.c.items(): c[m]=c.get(m,0)+v
        return J(c,min(s.o,b.o))
    __radd__=__add__
    def __neg__(s): return J({m:-v for m,v in s.c.items()},s.o)
    def __sub__(s,b): return s+(-j(b))
    def __rsub__(s,b): return j(b)-s
    def __mul__(s,b):
        b=j(b); o=min(s.o,b.o); c={}
        for m,v in s.c.items():
            for n,w in b.c.items():
                k=(m[0]+n[0],m[1]+n[1],m[2]+n[2],m[3]+n[3])
                if sum(k)<=o: c[k]=c.get(k,0)+v*w
        return J(c,o)
    __rmul__=__mul__
    def inv(s):
        a=s.v(); r=j(Q(1)/a)
        for _ in range(3): r=r*(2-s*r)
        return J(r.c,s.o)
    def __truediv__(s,b): return s*j(b).inv()
    def __rtruediv__(s,b): return j(b)*s.inv()
    def __pow__(s,n):
        if n<0: return (s**(-n)).inv()
        r=j(1)
        for _ in range(n): r=r*s
        return r
    def v(s): return s.c.get((0,0,0,0),Q(0))
    def d(s,i): return J({tuple(m[k]-(k==i) for k in R4):v*m[i] for m,v in s.c.items() if m[i]},s.o-1)
def j(a): return a if isinstance(a,J) else J({(0,0,0,0):Q(a)})
def var(i,a): return J({(0,0,0,0):Q(a),tuple(int(k==i) for k in R4):Q(1)})
def su(it):
    r=j(0)
    for a in it: r=r+a
    return r
def inv4(g):
    n=4; A=[[j(g[a][b]) for b in R4]+[j(int(a==b)) for b in R4] for a in R4]
    for c in R4:
        p=next(r for r in range(c,4) if A[r][c].v()!=0); A[c],A[p]=A[p],A[c]
        q=A[c][c].inv(); A[c]=[q*a for a in A[c]]
        for r in R4:
            if r!=c and A[r][c].c: f=A[r][c]; A[r]=[a-f*b for a,b in zip(A[r],A[c])]
    return [r[4:] for r in A]
def lc(p):
    if len(set(p))<4: return 0
    return (-1)**sum(p[a]>p[b] for a in R4 for b in range(a+1,4))
PERM=[(p,lc(p)) for p in product(R4,repeat=4) if lc(p)]
class Geo:
    def __init__(s,g,vol):
        s.g=g; s.G=inv4(g); s.vol=vol; G=s.G
        s.Gam=[[[su(G[a][m]*(g[m][b].d(c)+g[m][c].d(b)-g[b][c].d(m)) for m in R4 if G[a][m].c)*Q(1,2) for c in R4] for b in R4] for a in R4]
    def low(s,V): return [su(s.g[a][b]*V[b] for b in R4) for a in R4]
    def up(s,w): return [su(s.G[a][b]*w[b] for b in R4) for a in R4]
    def dot(s,u,w): return su(s.G[a][b]*u[a]*w[b] for a in R4 for b in R4)
    def dform(s,w): return [[w[b].d(a)-w[a].d(b) for b in R4] for a in R4]
    def up2(s,F): 
        M=[[su(s.G[a][c]*F[c][b] for c in R4) for b in R4] for a in R4]
        return [[su(M[a][c]*s.G[c][b] for c in R4) for b in R4] for a in R4]
    def star(s,F):
        U=s.up2(F); r=[[j(0)]*4 for _ in R4]
        for p,e in PERM: r[p[0]][p[1]]=r[p[0]][p[1]]+s.vol*U[p[2]][p[3]]*Q(e,2)
        return r
    def D1(s,w): return [[w[b].d(a)-su(s.Gam[m][a][b]*w[m] for m in R4) for b in R4] for a in R4]
    def D2(s,h): return [[[h[b][c].d(a)-su(s.Gam[m][a][b]*h[m][c]+s.Gam[m][a][c]*h[b][m] for m in R4) for c in R4] for b in R4] for a in R4]
    def riclin(s,h):
        D=s.D2(h); C=[[[su(s.G[c][d]*(D[a][b][d]+D[b][a][d]-D[d][a][b]) for d in R4)*Q(1,2) for b in R4] for a in R4] for c in R4]
        t=[su(C[c][a][c] for c in R4) for a in R4]; Dt=s.D1(t); Gm=s.Gam
        return [[su(C[c][a][b].d(c) for c in R4)+su(Gm[c][c][m]*C[m][a][b]-Gm[m][c][a]*C[c][m][b]-Gm[m][c][b]*C[c][a][m] for c in R4 for m in R4)-Dt[b][a] for b in R4] for a in R4]
    def riem(s):
        Gm=s.Gam
        return [[[[Gm[a][b][l].d(k)-Gm[a][b][k].d(l)+su(Gm[a][k][m]*Gm[m][b][l]-Gm[a][l][m]*Gm[m][b][k] for m in R4) for l in R4] for k in R4] for b in R4] for a in R4]
def kasner(pt):
    T,x,y,z=[var(i,a) for i,a in enumerate(pt)]; o=j(0)
    g=[[-9*T**4,o,o,o],[o,T**-2,o,o],[o,o,T**4,o],[o,o,o,T**4]]
    return Geo(g,3*T**5),[T*Q(1,3),x*Q(4,3),y*Q(1,3),z*Q(1,3)],(T,x,y,z)
def fam(e,c,pt):
    r,x,y,s=[var(i,a) for i,a in enumerate(pt)]; e,c=Q(e),Q(c)
    S=(e+c)*x**2+(e-c)*y**2; D=r**2+S**2
    W=[j(1),-2*(e-c)*y,2*(e+c)*x,j(0)]; B=[j(0),j(0),-4*((e+c)*Q(1,3)*x**3+(e-c)*x*y**2),j(1)]; L=(r+e*S)/D
    g=[[(W[a]*B[b]+W[b]*B[a])*Q(1,2)+L*B[a]*B[b]+(D if a==b and a in(1,2) else 0) for b in R4] for a in R4]
    return Geo(g,D*Q(1,2)),[r*Q(2,3),x*Q(1,3),y*Q(1,3),s*Q(4,3)],(r,x,y,s)
