"""Exact checks (sympy). 1: SZ (5.42)-(5.45). 2: sigma=-1. 3: gauge-invariant mass ratio at the cone. 4: normalization."""
from sympy import *
k, s, L, a0, A0, l, m0 = symbols('k sigma lambda0 a0 A0 l m0'); K = k**2; q = 1 - K
a1 = -K*(s + 2 + K)*L/(s - K)*a0 - 2*k*L*(1 + K)/(s - K)*A0                   # (5.44)
A1 = L*(K*A0 + k**3*a0)*(s + 2 + K)/((s - K)*(q + s))                          # (5.45)
print('(5.43) residual:', simplify((q + s)*A1 + k*a1 - K*L*A0))
print('sigma=-1: a1 =', factor(a1.subs(s, -1)), '; A1 =', factor(A1.subs(s, -1)))
print('Psi_out(-1): a0=0, A0=1-1/q -> a1 =', factor(a1.subs({s: -1, a0: 0, A0: 1 - 1/q})), '(translation solution (0, r) has a1 = 0, A1/A0 = -lambda0)')
e1 = -(s + K)/q; print('ingoing exponent -(sigma+k^2)/q_k at sigma=-1:', simplify(e1.subs(s, -1)))
# cone, v=0: r dm/dr + F^2 m = F^2 r/2 with F = r dphi/dr along v=0 (SZ (2.9)); background r=e^{-s}, phi=k s, so F=-k
rp, fp, mp = a0*exp(s*l), (A0)*exp((s + 1)*l), m0*exp(s*l); eps = symbols('eps')   # l = -log(-u), Phi(0)=0 so phi_p = Psi_p/r_k
r = exp(-l) + eps*rp; ph = k*l + eps*fp; m = K/(1 + K)/2*exp(-l) + eps*mp
F = r*diff(ph, l)/diff(r, l); E = r*diff(m, l)/diff(r, l) + F**2*m - F**2*r/2
print('background residual:', simplify(E.subs(eps, 0)))
M0 = solve(simplify(diff(E, eps).subs(eps, 0)*exp(-s*l)), m0)[0]
mu_p = factor(simplify(diff(2*m/r, eps).subs(eps, 0)*exp(-(s + 1)*l)).subs(m0, M0)); print('d(2m/r) at the cone / e^{(sigma+1)s} =', mu_p)
