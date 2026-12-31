"""Symbolic checks for BH_SCALAR_V2.md"""
import sympy as sp
u,v,L=sp.symbols('u v Lambda',real=True)
r,W,f=[sp.Function(n)(u,v) for n in ('r','W','phi')]  # W = Omega^2, metric -W du dv + r^2 dS, Ric = Lambda g + 2 dphi^2
d=sp.diff
eq={ d(r,u,v): -W/(4*r)*(1-L*r**2)-d(r,u)*d(r,v)/r,
     d(r,v,2): d(r,v)*d(W,v)/W-r*d(f,v)**2,
     d(r,u,2): d(r,u)*d(W,u)/W-r*d(f,u)**2,
     d(f,u,v): -(d(r,u)*d(f,v)+d(r,v)*d(f,u))/r }
def on(e): return sp.simplify(sp.expand(e.doit()).subs(eq).doit())
mu1=-4*d(r,u)*d(r,v)/W            # 1 - 2 w/r - L r^2/3
w=r/2*(1-L*r**2/3-mu1); a=(1-L*r**2)/r
kap=W/(-4*d(r,u)); gam=W/(4*d(r,v)); ze=d(f,u)/d(r,u); xi=d(f,v)/d(r,v)
T=[('w_v = r^2 phi_v^2/(2 kappa)',d(w,v)-r**2*d(f,v)**2/(2*kap)),
 ('w_u = -r^2 phi_u^2/(2 gamma)',d(w,u)+r**2*d(f,u)**2/(2*gam)),
 ('w_u = (1/2) r^2 (1-mu) zeta^2 r_u',d(w,u)-r**2*mu1*ze**2*d(r,u)/2),
 ('kappa_u/kappa = r zeta^2 r_u',d(kap,u)/kap-r*ze**2*d(r,u)),
 ('gamma_v/gamma = r xi^2 r_v',d(gam,v)/gam-r*xi**2*d(r,v)),
 ('zeta_v = -phi_v/r - kappa a zeta',d(ze,v)+d(f,v)/r+kap*a*ze),
 ('xi_u = -phi_u/r + gamma a xi',d(xi,u)+d(f,u)/r-gam*a*xi),
 ('(r r_v)_u = kappa (1-L r^2) r_u',d(r*d(r,v),u)-kap*(1-L*r**2)*d(r,u)),
 ('(r r_u)_v = -gamma (1-L r^2) r_v',d(r*d(r,u),v)+gam*(1-L*r**2)*d(r,v)),
 ('(r phi_v)_u = -r_v phi_u',d(r*d(f,v),u)+d(r,v)*d(f,u)),
 ('r_v = kappa(1-mu), r_u=-gamma(1-mu)',(d(r,v)-kap*mu1)**2+(d(r,u)+gam*mu1)**2)]
for n,e in T: assert on(e)==0,n; print('ok ',n)
# spherical constraints on a slice in area radius: h = x^-2 dr^2 + r^2 dS, k = ks ds^2 + kT r^2 dS, y = r kT, pi = phi_1
R=sp.symbols('r',positive=True); m,kT,p,pi=[sp.Function(n)(R) for n in ('m','kT','p','pi')]
y=R*kT; x2=1-2*m/R-L*R**2/3+y**2; mp=R**2*((x2*d(p,R)**2+pi**2)/2-y*d(p,R)*pi); ks=kT+R*d(kT,R)+R*pi*d(p,R)
# scalar curvature of x^-2 dr^2 + r^2 dS is 2/r^2 (1 - x^2) - 2 (x^2)'/r
Rs=2*(1-x2)/R**2-2*d(x2,R)/R; tr=ks+2*kT; k2=ks**2+2*kT**2
H=(Rs-k2+tr**2-2*L-2*pi**2-2*x2*d(p,R)**2).subs(d(m,R),mp); assert sp.simplify(H)==0; print('ok  Hamiltonian constraint')
# radial momentum: (div k - d tr k)_r = -2 kT' + 2 (ks-kT)/r = 2 pi phi'
assert sp.simplify(-2*d(kT,R)+2*(ks-kT)/R-2*pi*d(p,R))==0; print('ok  momentum constraint')
