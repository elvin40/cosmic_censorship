"""Is there ANY function chi with K.omega + chi g a linearized vacuum solution?  linRic(chi g) = -Hess chi - (box chi/2) g.
So Hess chi = N := M - (tr M/6) g, M = linRic(K.omega); integrability: D_c N_ab - D_a N_cb = Riem.dchi (4 unknowns dchi)."""
from jets import *
import sympy as sp
S=lambda q: sp.Rational(q.numerator,q.denominator)
def run(name,geo,K,X):
    k=geo.low(K); St=geo.star(geo.dform(k)); w=[su(K[a]*St[a][b] for a in R4) for b in R4]
    # check of the conformal formula with chi = X1^2*X2 + X0
    c=X[1]**2*X[2]+X[0]; g=geo.g; dc=[c.d(i) for i in R4]; He=geo.D1(dc); bx=su(geo.G[a][b]*He[a][b] for a in R4 for b in R4)
    L=geo.riclin([[c*g[a][b] for b in R4] for a in R4]); ok=all((L[a][b]+He[a][b]+bx*g[a][b]*Q(1,2)).v()==0 for a in R4 for b in R4)
    M=geo.riclin([[k[a]*w[b]+k[b]*w[a] for b in R4] for a in R4]); tr=su(geo.G[a][b]*M[a][b] for a in R4 for b in R4)
    N=[[M[a][b]-tr*g[a][b]*Q(1,6) for b in R4] for a in R4]; D=geo.D2(N); R=geo.riem()
    A=[];r=[]
    for c_ in R4:
        for a in range(c_):
            for b in R4: A.append([S(R[d][b][c_][a].v()) for d in R4]); r.append(S((D[c_][a][b]-D[a][c_][b]).v()))
    A=sp.Matrix(A); r=sp.Matrix(r); print(name,'formula ok',ok,'tr M',tr.v(),'rank A',A.rank(),'rank [A|r]',A.row_join(r).rank(),'=> integrable' if A.rank()==A.row_join(r).rank() else '=> NO chi')
run('Kasner',*kasner((1,Q(1,2),Q(2,3),Q(-3,5))))
run('g_2=F(2,0)',*fam(2,0,(1,Q(1,2),Q(1,3),Q(-1,5))))
run('F(2,1/2)',*fam(2,Q(1,2),(1,Q(1,2),Q(1,3),Q(-1,5))))
