# check Astra's claimed exact solution (IDEAS_ASTRA.md 4.1): Ric = 2 dphi dphi, and the constant 2 log(2+sqrt 3)
import sympy as sp
q,xi,th,ph=sp.symbols('q xi theta varphi',real=True);X=[q,xi,th,ph]
r2=sp.exp(-2*xi)*sp.cosh(2*q/sp.sqrt(3))
g=sp.diag(-sp.Rational(4,3)*r2,sp.Rational(4,3)*r2,r2,r2*sp.sin(th)**2);gi=g.inv()
Gam=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c): return sum(sp.diff(Gam[a][b][c],X[a])-sp.diff(Gam[a][b][a],X[c])+sum(Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a] for d in range(4)) for a in range(4))
phi=sp.sqrt(3)/2*sp.log(sp.cosh(2*q/sp.sqrt(3)))-xi/sp.sqrt(3)
ok=True
for b in range(4):
    for c in range(b,4):
        e=sp.simplify((Ric(b,c)-2*sp.diff(phi,X[b])*sp.diff(phi,X[c])).rewrite(sp.exp))
        if e!=0: ok=False;print('nonzero',b,c,e)
box=sum(sp.diff(sp.sqrt(-g.det())*gi[a,a]*sp.diff(phi,X[a]),X[a]) for a in range(4))
print('Einstein-scalar equations hold:',ok,'| wave equation residual:',sp.simplify(box.rewrite(sp.exp)))
z=sp.symbols('z');print('2*int_{-1}^{1} dz/(sqrt3+z) =',sp.N(2*sp.integrate(1/(sp.sqrt(3)+z),(z,-1,1)),12),' 2log(2+sqrt3)=',sp.N(2*sp.log(2+sp.sqrt(3)),12))
