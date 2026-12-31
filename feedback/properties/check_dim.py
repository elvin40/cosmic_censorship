"""Spherical symmetry with n-dimensional spheres (D = n+2): two identities used in PROPERTIES.md Section 7."""
import sympy as sp
r, n, rh = sp.symbols('r n r_h', positive=True)
# blueshift identity r_uv = (n-1) r_u r_v mu/(r(1-mu)) on the vacuum solution f = 1-(r_h/r)^(n-1), r_u = -f/2, r_v = f/2
mu = (rh / r)**(n - 1); f = 1 - mu
print('vacuum check:', sp.simplify(sp.diff(f / 2, r) * (-f / 2) - (n - 1) * (-f**2 / 4) * mu / (r * (1 - mu))))
# wave equation for psi = r^(n/2) phi: psi_uv = psi*[ (n/2) R_uv/R + (n/2)(n/2-1) R_u R_v/R^2 ]
u, v = sp.symbols('u v'); R, p = sp.Function('R', positive=True)(u, v), sp.Function('p')(u, v)
box = lambda q: sp.diff(q, u, v) + n / 2 * (sp.diff(R, u) * sp.diff(q, v) + sp.diff(R, v) * sp.diff(q, u)) / R
psi = R**(n / 2) * p
e = sp.diff(psi, u, v) - R**(n / 2) * box(p) - psi * (n / 2 * sp.diff(R, u, v) / R + n / 2 * (n / 2 - 1) * sp.diff(R, u) * sp.diff(R, v) / R**2)
print('wave check:', sp.simplify(sp.expand(e / R**(n / 2))))
