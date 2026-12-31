"""Exact tests of a metric: Ric = 0, L_K g = 2 g, invariants. Coordinates X, sympy matrix g."""
import sympy as sp
from fractions import Fraction
def _num(e,num): return Fraction(int(e.p),int(e.q)) if num and e.is_Rational else e
def _s(e): return sp.Rational(e.numerator,e.denominator) if isinstance(e,Fraction) else sp.simplify(e)
class _M(list):
    shape=(4,4)
    def __getitem__(s,k): return list.__getitem__(s,k[0])[k[1]] if isinstance(k,tuple) else list.__getitem__(s,k)
def geom(g,X):
    n=len(X); gi=g.inv().applyfunc(sp.together)
    dg=[[[sp.diff(g[a,b],X[c]) for c in range(n)] for b in range(n)] for a in range(n)]
    return gi,dg
def riemann_at(g,X,pt):
    """exact Riemann R_abcd at a point given as dict (rational numbers -> exact result)"""
    n=len(X); R=range(n); S=lambda e: _num(sp.sympify(e).subs(pt),num)
    num=all(sp.sympify(v).is_Rational for v in pt.values())
    g0=sp.Matrix(n,n,lambda a,b:sp.sympify(sp.sympify(g[a,b]).subs(pt))); gi=g0.inv()
    G0=g0; I0=gi
    if num and all(z.is_Rational for z in g0): gi=[[_num(gi[a,b],1) for b in R] for a in R]; gi=_M(gi)
    d1=[[[S(sp.diff(g[a,b],X[c])) for c in R] for b in R] for a in R]
    d2=[[[[S(sp.diff(g[a,b],X[c],X[d])) for d in R] for c in R] for b in R] for a in R]
    G=[[[(d1[a][b][c]+d1[a][c][b]-d1[b][c][a])/2 for c in R] for b in R] for a in R] # Gamma_abc, first index lower
    Rm={}
    for a in R:
     for b in R:
      for c in R:
       for d in R:
        Rm[a,b,c,d]=(d2[a][d][b][c]+d2[b][c][a][d]-d2[a][c][b][d]-d2[b][d][a][c])/2+sum(gi[e,f]*(G[e][b][c]*G[f][a][d]-G[e][b][d]*G[f][a][c]) for e in R for f in R)
    return g0,gi,Rm
def ricci(gi,Rm):
    n=gi.shape[0];R=range(n)
    return sp.Matrix(n,n,lambda b,d: _s(sum(gi[a,c]*Rm[a,b,c,d] for a in R for c in R)))
def kretsch(gi,Rm):
    n=4;R=range(4);import itertools
    up={}
    M=Rm
    for pos in range(4):
        N={}
        for i in itertools.product(R,repeat=4):
            N[i]=sum(gi[i[pos],e]*M[i[:pos]+(e,)+i[pos+1:]] for e in R)
        M=N
    return _s(sum(M[i]*Rm[i] for i in M))
def lie(g,X,K,w=2):
    n=len(X);R=range(n)
    return sp.Matrix(n,n,lambda a,b: sp.simplify(sum(K[c]*sp.diff(g[a,b],X[c])+g[c,b]*sp.diff(K[c],X[a])+g[a,c]*sp.diff(K[c],X[b]) for c in R)-w*g[a,b]))
def report(name,g,X,K,pts,out=None):
    L=lie(g,X,K); ok=L==sp.zeros(4,4); s=f"{name}: L_K g=2g {ok}"
    for p in pts:
        pt=dict(zip(X,p)); g0,gi,Rm=riemann_at(g,X,pt); Rc=ricci(gi,Rm)
        s+=f"\n  point {p}: Ric=0 {Rc==sp.zeros(4,4)}  Kretschmann {kretsch(gi,Rm)}  det {sp.simplify(g0.det())}"
    print(s,flush=True)
    if out:
        with open(out,'a') as f: f.write(s+f"\n  coords {X}\n  K {K}\n  g {g.tolist()}\n\n")
    return s
