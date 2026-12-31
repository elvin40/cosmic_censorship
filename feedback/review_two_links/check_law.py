"""Referee checks for COMBINE Theorem 1.
1. The algebra of step 3 on a sample: phi(e+u)-rho*phi(u) is far from polynomials of degree <=b for every rho, for wiggly and for one-sided laws; zero for monomials.
2. Bounded non-periodic wiggle is NOT enough: the Weierstrass function has c r^a <= osc <= C r^a at every point."""
import numpy as np
u = np.linspace(-4, 4, 4001); u = u[abs(u) > 1e-9]
def gap(phi, b, e=1.37):
    M = np.vander(u, b+1); best = 9
    y = phi(e+u); z = phi(u)
    B = np.column_stack([M, z]); c, *_ = np.linalg.lstsq(B, y, rcond=None); return abs(B@c-y).max()/abs(y).max()
g, D = .374, 3.4453
law = {"mass M: |t|^g e^{Psi} one side, 0 other": lambda t: np.where(t > 0, abs(t)**g*np.exp(.1*np.sin(2*np.pi*np.log(abs(t)+1e-300)/D)), 0),
       "threshold coordinate p=1, wiggle": lambda t: t*np.exp(.3*np.sin(4*np.pi*np.log(abs(t)+1e-300)/D)),
       "p=1, no wiggle, unequal sides": lambda t: np.where(t > 0, t, 2*t),
       "p=1, no wiggle, equal sides (time shift)": lambda t: t, "p=2, equal sides (rate = varsigma/2)": lambda t: t*t, "p=2, odd: t|t|": lambda t: t*abs(t)}
for k, f in law.items(): print("1. %-45s distance from the class: %.1e" % (k, gap(f, 3)))
a = .5; n = np.arange(0, 45); x = np.random.default_rng(0).random(200)
W = lambda x: (2.**(-a*n)*np.cos(2**n*2*np.pi*x[:, None] % (2*np.pi))).sum(1)
lo, hi = 9, 0
for j in range(4, 24):
    r = 2.**-j; o = np.array([abs(W(x+t*r)-W(x)) for t in np.linspace(-1, 1, 41)]).max(0)/r**a; lo = min(lo, o.min()); hi = max(hi, o.max())
print("2. Weierstrass a=1/2, 200 points, r=2^-4..2^-23: osc/r^a in [%.2f, %.2f]" % (lo, hi))
