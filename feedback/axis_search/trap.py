"""Hypothesis (T) of MODULI Theorem 2 on g_eps, g_j: with zero momentum along d_z a null geodesic obeys p_sigma^2-p_y^2=l^2 F(y), p_sigma constant,
(eta,rho)=e^sigma(cosh y,sinh y). F strictly decreasing, F->0 as y->infinity, so no ray stays inside a compact part of P. SYMBOLIC for g_eps; monotone factors for g_j."""
import sympy as sp
h,r,e,s,y=sp.symbols('eta rho epsilon sigma y',positive=True)
G=h**4+e**2*r**4;H=h**2+e**2*r**2;A=e*r**2*h**2*(r**2-h**2)/H
O=sp.Matrix([[H/G,H/G*A],[H/G*A,H/G*A**2+r**2*h**2*G/H]]); Oi=O.inv()
V=sp.factor(sp.simplify(G*Oi[1,1])); F=(h**2-r**2)*V      # conformal factor times inverse orbit metric, phi-phi
print('G g^{phiphi} =',V,'; F =',sp.factor(F))
x=sp.symbols('x',positive=True); Fx=sp.simplify(F.subs(r,sp.sqrt(x)*h)); print('F(x=(rho/eta)^2) =',sp.factor(Fx),' dF/dx =',sp.factor(sp.diff(Fx,x)))
Vz=sp.factor(sp.simplify(G*Oi[0,0])); Vzp=sp.factor(sp.simplify(G*Oi[0,1])); print('zz term',Vz,'degree 6; zphi term',Vzp,'degree 2')
print('g_j: F = const*rr*(1+rr^j)^(4-2/j)/(1-rr^(2j))^2, rr=u/v in (0,1): product of increasing functions of rr, value 0 at rr=0')
j=sp.symbols('j',positive=True); a=-sp.sqrt(2-1/j); print('exponent of S in conf*g^{phiphi}: ',sp.simplify((2*a*a-2*a)+2*a),'=',sp.simplify(4-2/j))
