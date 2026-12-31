"""Seed identity: the family is the inversion E->1/E (up to the constant 1+i eps) of a plane wave with X = boost + eps*rotation.
Checks the 3-metric and the norm: plane wave -2du dv+h du^2/u^2+dx^2+dy^2 in coordinates adapted to X."""
import sympy as sp
r,x,y,e,c,w=sp.symbols('r x y e c w',real=True)
P=c*(x**2-y**2); S=e*(x**2+y**2)+P; Qh=2*c*x*y; h=e*P-Qh
assert sp.simplify(sp.diff(h,x,2)+sp.diff(h,y,2))==0
dx,dy,dr=sp.symbols('dx dy dr')
W=-(sp.diff(S,y)*dx-sp.diff(S,x)*dy); dw=dr+sp.diff(Qh,x)*dx+sp.diff(Qh,y)*dy
new=(r+e*S)*(dx**2+dy**2)-(dr+W)**2/4                      # lambda' * (quotient metric) of the family
k=-e; lam=(r+Qh)+h+k**2*(x**2+y**2)
seed=lam*(dx**2+dy**2)-(dw-2*k*(x*dy-y*dx))**2/4            # lambda * (quotient metric) of the plane wave
print('3-metrics agree:',sp.expand(new-seed)==0)
E=(r+sp.I*S)/(1+sp.I*e); print('Re E*(1+e^2) = lambda:',sp.simplify(sp.expand(sp.re(sp.expand((r+sp.I*S)*(1-sp.I*e)))-lam))==0)
# quotient of the plane wave: verify directly
u,v,chi=sp.symbols('u v chi',positive=True)
