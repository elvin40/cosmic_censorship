"""Golden-ratio Bianchi II solution as inversion of a Kasner seed: Ricci = 0, end exponents, trapped spheres at both ends (|x|=R in the limiting Kasner slice, R>2t/(1-p3))."""
import sympy as sp
t,x,y,z=X=sp.symbols('t x y z',positive=True); s5=sp.sqrt(5); p=[(1-s5)/4,sp.Rational(1,2),(1+s5)/4]; b=1
lam=t**(2*p[0]); F=1+b**2*lam**2
e=sp.Matrix([0,1,0,4*b*p[0]*y])                       # dx+4 b p1 y dz
g=lam/F*e*e.T+F*sp.diag(-1,0,t**(2*p[1]),t**(2*p[2]))
gi=g.inv(); R=range(4)
G=[[[sum(gi[a,d]*(sp.diff(g[d,b_],X[c])+sp.diff(g[d,c],X[b_])-sp.diff(g[b_,c],X[d])) for d in R)/2 for c in R] for b_ in R] for a in R]
pt={t:sp.Float('0.83',40),y:sp.Float('0.37',40),x:1,z:1}
def Ric(b_,c): return sum(sp.diff(G[a][b_][c],X[a])-sp.diff(G[a][b_][a],X[c])+sum(G[a][a][d]*G[d][b_][c]-G[a][c][d]*G[d][b_][a] for d in R) for a in R)
print('sum p',sp.simplify(sum(p)),'sum p^2',sp.simplify(sum(q*q for q in p)))
print('max |Ricci| at a point',max(abs(sp.N(Ric(i,j).subs(pt),30)) for i in R for j in range(i,4)))
# t->infinity: F->1, exponents p. t->0: F~t^(4p1): proper time T~t^(1+2p1), exponents (-p1,p2+2p1,p3+2p1)/(1+2p1)
q=[sp.radsimp(sp.simplify(v/(1+2*p[0]))) for v in (-p[0],p[1]+2*p[0],p[2]+2*p[0])]; print('end exponents',p,[sp.simplify(v) for v in q],[sp.simplify(q[0]-p[2]),sp.simplify(q[1]-p[0]),sp.simplify(q[2]-p[1])])
print('trapped radius 2/(1-p3) =',sp.N(2/(1-p[2])))
