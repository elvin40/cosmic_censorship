"""Relativistic Larson-Penston solution, p = k rho: sound cone and past light cone (PROPERTIES.md Section 3).
Profile from ../../larson_penston/rlp.py. Floating point, not certified. Run: ../.venv/bin/python cones.py"""
import os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../larson_penston'))
import rlp

def local(x, D, W, k):
    """N lapse, G = sqrt(1+U^2-mu), U = dr/d(proper time), mu = 2m/r, q = 4 pi r^2 rho"""
    Sg = D ** ((1 + k) / (1 - k)); N = Sg ** (-k / (1 + k)) / (1 + k)
    U = np.sqrt(k) * x * (W - 1) * Sg ** (k / (1 + k)); q = 2 * k * x * x * Sg; mu = 2 * W * q
    return N, np.sqrt(1 + U * U - mu), U, mu, q

def speed(x, D, W, k):                       # speed of the line x = const relative to the fluid
    N, G, U, *_ = local(x, D, W, k); return (np.sqrt(k) * x / N + U) / G

def a_eff(x, D, W, k):                       # -(d log r_v / d log(1/r)) on an ingoing light ray
    *_, mu, q = local(x, D, W, k); return (mu - q * (1 - k)) / (1 - mu)

print('k      x_son  speed/sqrt(k)  nu       a(rlp)   1-nu    r_c     1-2nu   | a_son    | x_N    y_N    mu_N     a_N      T_uu form  zero of a')
P = rlp.path((0.001, 0.005, 0.01, 0.0105, 0.02, 0.03, 0.036))
for k, p in P.items():
    if k == 0: continue
    D, W = p.s; h = 1e-4; xs = p.xs
    f = lambda t: np.log(speed(xs + t, D(t), W(t), k))
    nu = xs * (f(h) - f(-h)) / (2 * h) * (p.W0 + k) / (1 + k)      # d/dlog of the comoving label
    t0 = 0.02 * xs
    o = solve_ivp(rlp.rhs, (xs + t0, 400 * xs), [D(t0), W(t0)], args=(k,), method='DOP853', rtol=1e-11, atol=1e-14, dense_output=True)
    g = lambda x: speed(x, *o.sol(x), k) - 1
    xN = brentq(g, xs + t0, 390 * xs); DN, WN = o.sol(xN); N, G, U, mu, q = local(xN, DN, WN, k)
    aN = a_eff(xN, DN, WN, k); aT = (1 + k) * q / (G - U) ** 2       # 4 pi r^2 T_uu/(r_u)^2
    x0 = brentq(lambda x: a_eff(x, *o.sol(x), k), xs + t0, xN)
    sp = speed(xs, p.W0, p.W0, k) / np.sqrt(k)
    assert abs(sp - 1) < 1e-8 and abs(nu - p.a) < 1e-5 and abs(aN / aT - 1) < 1e-6, (sp, nu, p.a, aN, aT)
    print(f'{k:<6} {xs:.4f} {sp:.9f}    {nu:.5f}  {p.a:.5f}  {1-nu:.4f}  {(1-nu)/nu:.4f}  {1-2*nu:+.4f} | {a_eff(xs,p.W0,p.W0,k):+.5f} | {xN:.3f} {WN:.4f} {mu:.5f}  {aN:.5f}  {aT:.5f}    {x0:.3f}')
