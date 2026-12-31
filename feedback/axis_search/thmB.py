"""Check of the vacuum step of Theorem B: Ricci of -dt^2+t^{2a}(dx+C y dz)^2+t^{2b}dy^2+t^{2c}dz^2 (constant C), frame component 11."""
import sympy as sp
t,x,y,z=X=sp.symbols('t x y z',positive=True); a,b,c,C=sp.symbols('a b c C')
w=sp.Matrix([0,1,0,C*y]); g=sp.diag(-1,0,t**(2*b),t**(2*c))+t**(2*a)*w*w.T; gi=sp.simplify(g.inv())
G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
R=lambda j,k:sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(4)) for i in range(4))
r=sp.powsimp(sp.expand(sp.simplify(R(1,1)*t**(-2*a)))); print('R_11 =',sp.simplify(r-(a*(a+b+c-1)/t**2+C**2/2*t**(2*a-2*b-2*c))),'(difference from the formula)')
