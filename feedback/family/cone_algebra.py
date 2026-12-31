# Homogeneous null surfaces r=u(x), u=x^T A x, invariant under d_sigma and K:  |grad u + J grad S|^2 = 4(u+eps S).
import sympy as sp
e,c,k,x,y=sp.symbols('e c k x y',real=True)
z=c*(e-sp.I)/(k-2*sp.I*e); b=sp.re(sp.expand_complex(z)); dp=sp.im(sp.expand_complex(z))
a=(1+k)/2; A=sp.Matrix([[a+b,dp-c],[dp-c,a-b]]); M=sp.diag(e+c,e-c); J=sp.Matrix([[0,-1],[1,0]]); C=A+J*M
R=(C.T*C-A-e*M).applyfunc(sp.together)
Q=(1-k**2)*(k**2+4*e**2)-4*c**2*(1+e**2)
for i in range(2):
  for j in range(2):
    n=sp.numer(sp.together(R[i,j])); print(i,j,'divisible by Q:',sp.rem(sp.Poly(sp.expand(n),k),sp.Poly(sp.expand(Q),k)).as_expr()==0)
print('tr C =',sp.simplify(C.trace()),' (=1+k); det C =',sp.factor(sp.simplify(C.det())))
# expansion of d_sigma-invariant tubes on r=u: L_V(Cx x dx) = -tr C (Cx x dx), V=-Cx (future generator)
