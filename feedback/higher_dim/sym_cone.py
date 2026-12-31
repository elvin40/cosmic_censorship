"""Log coefficient at the cone from the An-Zhang field directly (not from their printed matrix)."""
import sympy as sp
y,z,g,ys=sp.symbols('y zeta gamma y_s',positive=True); k=1/sp.sqrt(2)
f=[(1-2*z)*y*(g+k)*(3*g*z-2*g+k*z)/(1-z),(1-2*z)*(-(2*(g+k)**2+1-k*k)*z*z+((g+k)**2+1-k*k)*z),
   (1-2*z)*(g**3+(1/k+2*k)*g*g+g)-k*k*z*g-(1-z)/k*(1-1/y)]
pt={y:ys,z:sp.Rational(1,2),g:sp.solve(f[2].subs({y:ys,z:sp.Rational(1,2)}),g)[0]}
A=sp.Matrix(f).jacobian([y,z,g]).subs(pt).applyfunc(sp.simplify)
print('g*',sp.simplify(pt[g]),A,[sp.simplify(e) for e in A.eigenvals()])
lam=sp.simplify(A[1,1]); print('lam',lam,'log coeff',sp.factor(A[2,1]+A[2,0]*A[0,1]/lam))
