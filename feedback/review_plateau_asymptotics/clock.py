"""(4.1) derived again from the cone equations (symbolic), without the metric: self-similar solution on a cone, z=tanh, z_y=2k(1-z^2)/(1+k z), k=1/sqrt3, y=log x outward."""
import sympy as S
z=S.symbols('z'); k=1/S.sqrt(3); zy=2*k*(1-z**2)/(1+k*z); th=-(S.sqrt(3)*z+1)/(S.sqrt(3)+z); a=(1+z**2)/(3-z**2); L=lambda f:S.diff(f,z)*zy
print('a equation:',S.simplify(L(S.log(1+a))-(th**2-a)))
W=1-k*z                          # B/x up to a factor; W_y=W(a-1)
print('B equation:',S.simplify(L(S.log(W))-(a-1)))
c,g=S.symbols('c g'); sg=S.simplify(L(th)+th); N=S.symbols('N')
# field equation sigma(N W-1+g)=s-a N W theta for constants N, s, g
e=S.together(sg*(N*W-1+g)-c+a*N*W*th); n=S.Poly(S.expand(S.radsimp(S.numer(e))),z); print('field equation solved by',S.solve(n.coeffs(),[N,g,c],dict=True))
print('lambda=W(-1)/W(z):',S.simplify(W.subs(z,-1)/W),' at z=1:',S.radsimp(S.simplify(W.subs(z,-1)/W.subs(z,1))))
