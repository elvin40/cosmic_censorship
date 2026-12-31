"""Derivation checks with 120-digit Taylor jets at random points (Schwartz-Zippel style identity tests, not symbolic proofs).
Uses the production function rlp.coeffs, so the code that computes the spectrum is what gets checked."""
import random, numpy as np, mpmath as mp
from rlp import S, coeffs, Bden, nums
mp.mp.dps = 120; random.seed(1); K = 8
R = lambda a, b: mp.mpf(random.randint(a, b)) / 100
def ser(c): return S(np.array(list(c) + [mp.mpf(0)] * (K - len(c)), dtype=object))
def F(M, V, Ms, Vs, x, e):
    """areal self-similar form of the comoving Einstein-Euler system (NOTES 3.1); Ms, Vs are the s-derivatives"""
    S_ = M.d() / x ** 2; N = S_ ** (-e / (1 + e)) / (1 + e); G = 1 + e * V ** 2 - 4 * e * M / x
    return Ms + x * M.d() - M + (1 + e) * N * V * M.d(), Vs + x * V.d() + N * V * V.d() + N * (G / (1 + e) * S_.d() / S_ + 2 * M / x ** 2 + 2 * e * x * S_)
def small(q, tol=mp.mpf(10) ** -25, n=3): assert max(abs(c) for c in q.c[:n]) < tol, [mp.nstr(c, 5) for c in q.c[:n]]
for trial in range(5):
    e = R(1, 30) if trial < 4 else mp.mpf(0); lam = R(-90, 300); x = ser([R(20, 90), mp.mpf(1)])
    D, W = [R(35, 90)], [R(35, 90)]
    for n in range(K - 1):                                       # jets of the GHJ system (E:RODE),(E:WODE)
        d, w = ser(D), ser(W); B = Bden(x, d, w, e); a, b = nums(x, d, w, e)
        D.append((a / B).c[n] / (n + 1)); W.append(((1 - 3 * w) / x + b / B).c[n] / (n + 1))
    D, W = ser(D), ser(W); q = (1 + e) / (1 - e); Sg = D ** q; M0 = W * x * x * x * Sg; V0 = x * (W - 1) * D ** (e / (1 - e)); z = ser([])
    small(M0.d() - x ** 2 * Sg)                                  # local mean-density identity
    for E in F(M0, V0, z, z, x, e): small(E)                     # steady state = GHJ system
    # linearization: difference quotient with step 1e-40 at 120 digits against the hand-derived rlp.coeffs
    m, v = ser([R(-90, 90) for _ in range(5)]), ser([R(-90, 90) for _ in range(5)]); h = mp.mpf(10) ** -40
    def lin(m, v, lam): return [(p - r) / h for p, r in zip(F(M0 + h * m, V0 + h * v, h * lam * m, h * lam * v, x, e), F(M0, V0, z, z, x, e))]
    U = x ** 2 * Sg; N = Sg ** (-e / (1 + e)) / (1 + e); c = x * (W + e) / (1 + e)
    th, sg = m / U, m.d() / U; v = -((lam - 1) * th + c * sg) / ((1 + e) * N)       # v from the first equation
    E1, E2 = lin(m, v, lam); small(E1)
    hh, b, P, _, Q0, Q1 = coeffs(x, D, W, D.d(), W.d(), e)
    small(th.d() - (sg - hh * th)); small(E2 - (b * sg.d() - (P[0] + lam * P[1] + lam ** 2 * P[2]) * th - (Q0 + lam * Q1) * sg))
    lg = (1 - e) / (1 + e)
    for E in lin(x * M0.d() - M0, x * V0.d(), lg): small(E)      # gauge mode
    if e == 0:                                                   # arXiv:2509.12435 (E:PSILA), psi = m/x^2
        psi = m / x ** 2; Dy = lambda f: f.d() + 2 * f / x; w = 1 - x ** 2 * W ** 2; k = 1 - lam; vL = x * W
        PS = Dy(psi).d() + ((w.d() + 2 * k * vL) / w - D.d() / D) * Dy(psi) + (2 * D + 2 * k * vL.d() - (1 + k) * k) / w * psi
        small(E2 * D - w * PS)
print('derive.py: steady state, linearization, gauge mode (4 random eps) and eps=0 limit (E:PSILA) all agree')
