"""Radial analytic modes of the relativistic Larson-Penston (RLP) solution, p = eps*rho.

Profile: GHJ system (arXiv:2112.10826, E:RODE, E:WODE) in x = r/(sqrt(eps)(-t)).
Modes:   (M,V) = (M0,V0) + e^{lam s}(m,v), s=-log(-t), derivation in NOTES.md 3 and derive.py.
Three spectral methods:
  A  roots of the matching determinant F(lam) (Taylor series at both singular points + ODE)
  B  argument principle for F on a rectangle
  C  Chebyshev collocation matrix eigenvalues (no shooting, no boundary condition at the sonic point)
"""
import csv, os, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals

# ---------- truncated Taylor series; coefficient index = last axis ----------
class S:
    __array_ufunc__ = None
    def __init__(s, c): s.c = np.asarray(c)
    def _o(s, o):
        if isinstance(o, S): return o
        c = np.zeros(np.shape(o) + (s.c.shape[-1],), np.result_type(np.asarray(o), float)); c[..., 0] = o
        return S(c)
    def __add__(s, o): return S(s.c + s._o(o).c)
    __radd__ = __add__
    def __neg__(s): return S(-s.c)
    def __sub__(s, o): return S(s.c - s._o(o).c)
    def __rsub__(s, o): return s._o(o) - s
    def __mul__(s, o):
        if not isinstance(o, S): return S(s.c * np.asarray(o)[..., None])
        a, b = s.c, o.c; n = a.shape[-1]
        if a.ndim == b.ndim == 1: return S(np.convolve(a, b)[:n])
        r = [sum(a[..., k] * b[..., i - k] for k in range(i + 1)) for i in range(n)]
        return S(np.stack(np.broadcast_arrays(*r), -1))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = s._o(o); a, b = s.c, o.c; r = []
        if a.ndim == b.ndim == 1:
            r = np.zeros(a.size, np.result_type(a, b)); r[0] = a[0] / b[0]
            for i in range(1, a.size): r[i] = (a[i] - r[:i] @ b[i:0:-1]) / b[0]
            return S(r)
        for i in range(a.shape[-1]):
            r.append((a[..., i] - sum(r[k] * b[..., i - k] for k in range(i))) / b[..., 0])
        return S(np.stack(np.broadcast_arrays(*r), -1))
    def __rtruediv__(s, o): return s._o(o) / s
    def __pow__(s, p):
        if p == 2: return s * s
        a = s.c; r = [a[..., 0] ** p]
        if a.ndim == 1:
            j = np.arange(a.size); r = np.zeros_like(a); r[0] = a[0] ** p
            for i in range(1, a.size): r[i] = ((p * j[1:i + 1] - (i - j[1:i + 1])) * a[1:i + 1]) @ r[i - 1::-1][:i] / (i * a[0])
            return S(r)
        for i in range(1, a.shape[-1]):
            r.append(sum((p * k - (i - k)) * a[..., k] * r[i - k] for k in range(1, i + 1)) / (i * a[..., 0]))
        return S(np.stack(r, -1))
    def d(s):
        c = np.zeros_like(s.c); n = c.shape[-1]; c[..., :-1] = s.c[..., 1:] * np.arange(1, n); return S(c)
    def shift(s):  # divide by the local variable (constant term must vanish)
        c = np.zeros_like(s.c); c[..., :-1] = s.c[..., 1:]; return S(c)
    def __call__(s, t): return np.polynomial.polynomial.polyval(t, np.moveaxis(s.c, -1, 0), tensor=False)

# ---------- background ----------
def Bden(x, D, W, e): return D ** (-2 * e / (1 - e)) - ((W + e) ** 2 - e * (W - 1) ** 2 + 4 * e * D * W) * x ** 2
def nums(x, D, W, e): return -2 * x * (1 - e) * D * (W + e) * (D - W), 2 * x * (1 + e) * W * (W + e) * (D - W)
def rhs(x, y, e):
    D, W = y; B = Bden(x, D, W, e); a, b = nums(x, D, W, e)
    return [a / B, (1 - 3 * W) / x + b / B]
def res(x, D, W, e):  # polynomial form of the ODEs; vanishes on solutions
    B = Bden(x, D, W, e); a, b = nums(x, D, W, e)
    return B * D.d() - a, x * B * W.d() - B * (1 - 3 * W) - x * b

def center(D0, e, n=16):
    """series in x (even), n even terms"""
    N = 2 * n; D, W = np.zeros(N), np.zeros(N); D[0], W[0] = D0, 1 / 3; x = np.zeros(N); x[1] = 1
    for k in range(2, N, 2):
        def r(dD, dW):
            K = k + 1
            a, b = D[:K].copy(), W[:K].copy(); a[k] = dD; b[k] = dW
            u, v = res(S(x[:K]), S(a), S(b), e); return np.array([u.c[k - 1], v.c[k]])
        h = max(1., D0) ** (k / 2)                       # probe size matched to the coefficient growth
        r0 = r(0, 0); A = np.stack([r(h, 0) - r0, r(0, h) - r0], -1); D[k], W[k] = h * np.linalg.solve(A, -r0)
    return S(D), S(W)

def sonic(xs, W0, D1, W1, e, n=30):
    """series in t=x-xs, given the first two orders"""
    D, W = np.zeros(n), np.zeros(n); D[:2] = W0, D1; W[:2] = W0, W1; x = np.zeros(n); x[0], x[1] = xs, 1
    for k in range(2, n):
        def r(dD, dW):
            K = k + 1; a, b = D[:K].copy(), W[:K].copy(); a[k] = dD; b[k] = dW
            u, v = res(S(x[:K]), S(a), S(b), e); return np.array([u.c[k], v.c[k]])
        h = (2 / abs(xs)) ** k
        r0 = r(0, 0); A = np.stack([r(h, 0) - r0, r(0, h) - r0], -1); D[k], W[k] = h * np.linalg.solve(A, -r0)
    return S(D), S(W)

class Profile:
    def __init__(p, e, guess, nc=16, ns=30, rtol=1e-12, fc=0.02, fs=0.02):
        """guess = (D0, xs, W0, D1, W1): 5 unknowns, 5 equations (B=0, two order-1 relations, two matching)"""
        p.e = e; p.nc, p.ns = nc, ns
        def shoot(u):
            D0, xs, W0, D1, W1 = u; xm = 0.5 * xs; o = dict(method='DOP853', rtol=rtol, atol=1e-14, args=(e,))
            c = center(D0, e, nc); s = sonic(xs, W0, D1, W1, e, ns)
            a0 = min(fc, .1 / np.sqrt(D0)) * xs; a1 = xs * (1 - fs)
            L = solve_ivp(rhs, (a0, xm), [c[0](a0), c[1](a0)], dense_output=True, **o)
            R = solve_ivp(rhs, (a1, xm), [s[0](a1 - xs), s[1](a1 - xs)], dense_output=True, **o)
            return c, s, L, R, a0, a1, xm
        def eqs(u):
            D0, xs, W0, D1, W1 = u
            X, a, b = S([xs, 1.]), S([W0, D1]), S([W0, W1]); r = res(S([xs, 1., 0]), S([W0, D1, 0]), S([W0, W1, 0]), e)
            c, s, L, R, *_ = shoot(u)
            if not (L.success and R.success): return np.full(5, 1e3)
            m = (L.y[:, -1] - R.y[:, -1])
            return np.array([Bden(xs, W0, W0, e), r[0].c[1], r[1].c[1], m[0] / D0 ** .5, m[1]])
        def safe(u):
            try: return eqs(u)
            except (np.linalg.LinAlgError, ValueError, AssertionError): return np.full(5, np.inf)
        u = np.array(guess, float); f = safe(u)                 # damped Newton, finite-difference Jacobian
        for _ in range(40):
            if np.abs(f).max() < 1e-14: break
            h = 1e-6 * np.maximum(abs(u), .1)
            J = np.stack([(safe(u + d) - safe(u - d)) / (2 * d.sum()) for d in np.diag(h)], -1); du = np.linalg.solve(J, -f); t = 1.
            while t > 1e-3 and not np.abs(g := safe(u + t * du)).max() < np.abs(f).max(): t /= 2
            if t <= 1e-3: break
            u, f = u + t * du, g
            if np.abs(du / np.maximum(abs(u), .1)).max() < 1e-13: break
        p.u, p.resid = u, np.abs(f).max()
        assert p.resid < 1e-9, (e, u, p.resid)
        p.c, p.s, p.L, p.R, p.a0, p.a1, p.xm = shoot(u); p.D0, p.xs, p.W0, p.D1, p.W1 = u
        co = coeffs(*p.sonic_args(), e); p.sc = co
        # sonic exponent: b*sig' = P*th + (Q0+lam*Q1)*sig, b ~ b1 t; second index of sig is (Q0+lam Q1)/b1
        b1 = co[1].c[1]; p.q0, p.q1 = co[4].c[0] / b1, co[5].c[0] / b1
        p.a = -1 / p.q1   # nonanalytic solution: sig ~ t^{-1-(lam-1)/a}
    def sonic_args(p):
        x = np.zeros(p.ns); x[0], x[1] = p.xs, 1; return S(x), p.s[0], p.s[1], p.s[0].d(), p.s[1].d()
    def __call__(p, x):
        x = np.atleast_1d(np.asarray(x, float)); out = np.empty((2, x.size))
        for i, xi in enumerate(x):
            if xi <= p.a0: out[:, i] = p.c[0](xi), p.c[1](xi)
            elif xi <= p.xm: out[:, i] = p.L.sol(xi)
            elif xi <= p.a1: out[:, i] = p.R.sol(xi)
            else: out[:, i] = p.s[0](xi - p.xs), p.s[1](xi - p.xs)
        return out

# ---------- first-order mode system: th=m/U, sig=m'/U, U=x^2 Sigma; th'=sig-h th, b sig'=(P0+lam P1+lam^2 P2) th+(Q0+lam Q1) sig ----------
def coeffs(x, D, W, Dp, Wp, e):
    q, k = (1 + e) / (1 - e), e / (1 + e); eta = 2 * e / (1 - e)
    Sg = D ** q; T = q * Dp / D; h = 2 / x + T; N = D ** (-eta / 2) / (1 + e); f = D ** (eta / 2)
    V = x * (W - 1) * f; Vp = (W - 1) * f + x * Wp * f + V * (eta / 2) * Dp / D
    c = x * (W + e) / (1 + e); cp = (W + e) / (1 + e) + x * Wp / (1 + e)
    G = 1 + e * V ** 2 - 4 * e * W * x ** 2 * Sg
    be = -c / ((1 + e) * N); al = -1 / ((1 + e) * N)         # v = (lam-1) al th + be sig
    E0 = G * T / (1 + e) + 2 * x * Sg * W + 2 * e * x * Sg
    b = c * be + N * G / (1 + e)
    X = c * al * (k * T - h) + N * al * Vp + 2 * e * N * V * al * T / (1 + e)      # times (lam-1)
    Y = -4 * e * N * x * Sg * T / (1 + e) + 2 * N * Sg
    Q = c * al * (-1.) + c * be * (cp / c + k * T) - k * N * V * Vp + N * be * Vp - k * N * E0 + 2 * e * N * V * be * T / (1 + e) + 2 * e * N * x * Sg
    Q1 = be + c * al
    # terms: th[ (lam)(lam-1) al + (lam-1) X + Y ] + sig[ Q + lam Q1 ] + b sig' = 0
    return h, b, [-1. * (Y - X), -1. * (X - al), -1. * al], None, -1. * Q, -1. * Q1

def FF(p, lams, nc=None, ns=None, rtol=1e-11, xm=None, reg=3):
    """matching determinant; entire for Re(lam) > 1-(reg+1) a after removal of the poles at lam=1-n a, n=1..reg"""
    lams = np.atleast_1d(np.asarray(lams, complex)); e = p.e; nl = lams.size
    # sonic series: th0=1
    h, b, P, _, Q0, Q1 = p.sc; n = p.ns; xm = xm or 0.5 * p.xs
    th = np.zeros((nl, n), complex); sg = np.zeros((nl, n), complex); th[:, 0] = 1
    PP = P[0].c + lams[:, None] * P[1].c + lams[:, None] ** 2 * P[2].c; QQ = Q0.c + lams[:, None] * Q1.c
    for i in range(n):
        if i: th[:, i] = (sg[:, i - 1] - sum(h.c[j] * th[:, i - 1 - j] for j in range(i))) / i
        r = sum(PP[:, j] * th[:, i - j] for j in range(i + 1)) + sum(QQ[:, j] * sg[:, i - j] for j in range(1, i + 1))
        r = r - sum(b.c[j] * (i - j + 1) * sg[:, i - j + 1] for j in range(2, i + 1))
        sg[:, i] = r / (i * b.c[1] - QQ[:, 0])
    # b.c[0]=0; order i of b*sig' is sum_{j>=1} b_j (i-j+1) sg_{i-j+1}
    t = p.a1 - p.xs; ys = np.stack([S(th)(t), S(sg)(t)])
    xz = np.zeros(2 * p.nc); xz[1] = 1
    Dc, Wc = p.c
    # regular solution at the center: th = x*a, sig = s2, both even series; a(0)=1, s2(0)=3
    N = 2 * p.nc - 2; X = S(xz)
    xh = 2 + X * ((1 + e) / (1 - e)) * Dc.d() / Dc                                     # x*h
    cc = coeffs_center(X, Dc, Wc, e)
    a, s2 = np.zeros((nl, N), complex), np.zeros((nl, N), complex); a[:, 0] = 1; s2[:, 0] = 3
    b0, Pq, Q0q, Q1q = cc
    PPc = Pq[0].c + lams[:, None] * Pq[1].c + lams[:, None] ** 2 * Pq[2].c; QQc = Q0q.c + lams[:, None] * Q1q.c
    for i in range(2, N, 2):
        # x sig' b = (x P)(x a) + xQ sig  with xP*x and xQ series starting at order 0; order-0 cancels
        # th eq: (i+1) a_i = s_i - sum xh_j a_{i-j};  2x2 solve for (a_i, s_i)
        ra = -sum(xh.c[j] * a[:, i - j] for j in range(1, i + 1))
        rs = sum(PPc[:, j] * a[:, i - j] for j in range(1, i + 1)) + sum(QQc[:, j] * s2[:, i - j] for j in range(1, i + 1)) \
            - sum(b0.c[j] * (i - j) * s2[:, i - j] for j in range(1, i))
        # (i+3) a - s = ra ;  -P0 a + (i b0 - Q0) s = rs
        A11, A12, A21, A22 = i + 3, -1, -PPc[:, 0], i * b0.c[0] - QQc[:, 0]; det = A11 * A22 - A12 * A21
        a[:, i] = (ra * A22 - A12 * rs) / det; s2[:, i] = (A11 * rs - A21 * ra) / det
    yc = np.stack([p.a0 * S(a)(p.a0), S(s2)(p.a0)])
    def go(x0, y0, x1):
        def f(x, y):
            D, W = p(x)[:, 0]; Dp, Wp = rhs(x, (D, W), e); h, b, P, _, q0, q1 = coeffs(x, D, W, Dp, Wp, e)
            y = y.reshape(2, -1)
            return np.concatenate([y[1] - h * y[0], ((P[0] + lams * P[1] + lams ** 2 * P[2]) * y[0] + (q0 + lams * q1) * y[1]) / b])
        s = solve_ivp(f, (x0, x1), y0.ravel(), method='DOP853', rtol=rtol, atol=1e-13 * np.abs(y0).max())
        assert s.success, s.message
        return s.y[:, -1].reshape(2, -1)
    l, r = go(p.a0, yc, xm), go(p.a1, ys, xm)
    F = l[0] * r[1] - l[1] * r[0]
    for j in range(1, reg + 1): F = F * (j + (lams - 1) / p.a)
    return F

def coeffs_center(X, D, W, e):
    """x-multiplied coefficients at the center: returns b, x*P*x, x*Q0, x*Q1 as series in x"""
    n = X.c.shape[-1]; q, k = (1 + e) / (1 - e), e / (1 + e); eta = 2 * e / (1 - e)
    Dp, Wp = D.d(), W.d(); Sg = D ** q; T = q * Dp / D; f = D ** (eta / 2); N = 1 / (f * (1 + e))
    V = X * (W - 1) * f; Vp = (W - 1) * f + X * Wp * f + V * (eta / 2) * Dp / D
    w = (W + e) / (1 + e); c = X * w; cp = w + X * Wp / (1 + e); G = 1 + e * V ** 2 - 4 * e * W * X * X * Sg
    al = -1. / ((1 + e) * N); be = c * al; xh = 2 + X * T
    E0 = G * T / (1 + e) + 2 * X * Sg * W + 2 * e * X * Sg
    b = c * be + N * G / (1 + e)
    XX = w * al * (k * X * T - xh) + N * al * Vp + 2 * e * N * V * al * T / (1 + e)
    Y = -4 * e * N * X * Sg * T / (1 + e) + 2 * N * Sg
    Q = -1. * c * al + be * cp + k * T * c * be - k * N * V * Vp + N * be * Vp - k * N * E0 + 2 * e * N * V * be * T / (1 + e) + 2 * e * N * X * Sg
    Q1 = be + c * al
    return b, [-1. * X * X * (Y - XX), -1. * X * X * (XX - al), -1. * X * X * al], -1. * X * Q, -1. * X * Q1

# ---------- method A ----------
def root(p, l0, it=30, **k):
    a, b = complex(l0), complex(l0) + 1e-3; fa, fb = FF(p, [a, b], **k)
    for _ in range(it):
        c = b - fb * (b - a) / (fb - fa); a, fa = b, fb; b = c; fb = FF(p, b, **k)[0]
        if abs(b - a) < 1e-11 or fb == 0: break
    return b

# ---------- method B ----------
def winding(p, re=(0., 15.), im=40., **k):
    """number of zeros of F in [re]x[-im,im]; F(conj)=conj F, so the upper half contour is enough"""
    pts = np.concatenate([re[1] + 1j * np.linspace(0, im, 120), np.linspace(re[1], re[0], 60)[1:] + 1j * im, re[0] + 1j * np.linspace(im, 0, 240)[1:]])
    f = FF(p, pts, **k)
    for _ in range(8):
        d = np.abs(np.angle(f[1:] / f[:-1])); bad = np.where(d > 0.5)[0]
        if not bad.size: break
        new = (pts[bad] + pts[bad + 1]) / 2; pts = np.insert(pts, bad + 1, new); f = np.insert(f, bad + 1, FF(p, new, **k))
    d = np.angle(f[1:] / f[:-1]); return 2 * d.sum() / (2 * np.pi), np.abs(d).max(), pts.size

# ---------- method C ----------
def cheb(n):
    j = np.arange(n + 1); z = np.cos(np.pi * j / n); c = np.where((j == 0) | (j == n), 2., 1.) * (-1.) ** j
    dz = z[:, None] - z[None]; M = np.outer(c, 1 / c) / (dz + np.eye(n + 1)); return M - np.diag(M.sum(1)), z
def colloc(p, n=50, fac=1.0):
    """state (a,b): m=x^3 a(xi), v=x b(xi), xi=x^2 on [0,(fac xs)^2]; direct linearization of the evolution system, own derivative of the profile"""
    e = p.e; M, z = cheb(n); L = (fac * p.xs) ** 2; xi = L * (1 + z) / 2; Dx = M * 2 / L; x = np.sqrt(np.maximum(xi, 0)); I = np.eye(n + 1)
    D, W = p(x); dg = lambda v: np.diag(v)
    Sg = D ** ((1 + e) / (1 - e)); Sx = Dx @ Sg; k = e / (1 + e); N = Sg ** (-k) / (1 + e); u = (W - 1) * D ** (e / (1 - e))   # V0=x u
    ux = Dx @ u; G = 1 + e * xi * u ** 2 - 4 * e * xi * W * Sg; T = 2 * Sx / Sg                                  # Sigma'/Sigma = x T
    sg = dg(1 / Sg) @ (3 * I + 2 * dg(xi) @ Dx)                                                                  # delta Sigma/Sigma from a
    X3 = 3 * I + 2 * dg(xi) @ Dx; X1 = I + 2 * dg(xi) @ Dx; w = 1 + N * u                                        # x d/dx on x^3 a and x b
    Vp = u + 2 * xi * ux; E0 = G * T / (1 + e) + 2 * W * Sg + 2 * e * Sg                                          # E0 = x * (..)
    A11 = I - dg(w) @ X3; A12 = -dg((1 + e) * N * Sg)
    A22 = -dg(w) @ X1 - dg(N * Vp) - dg(N * 2 * e * xi * u * T / (1 + e))
    A21 = dg(k * N * u * Vp + k * N * E0) @ sg - dg(N * G / (1 + e)) @ (2 * Dx @ sg) + dg(4 * e * N * xi * T / (1 + e)) - 2 * dg(N) - dg(2 * e * N * Sg) @ sg
    return eigvals(np.block([[A11, A12], [A21, A22]]))
def colloc_modes(p, re=-0.05, n=(26, 34), tol=1e-4, **k):
    a, b = (colloc(p, m, **k) for m in n)
    a, b = a[(a.real > re) & (abs(a) < 60)], b[(b.real > re) & (abs(b) < 60)]
    return np.array(sorted([l for l in b if a.size and np.abs(a - l).min() < tol * (1 + abs(l))], key=lambda l: -l.real)), b

# ---------- driver ----------
def guess(D0, xs, lp=True):
    """eps=0 sonic data: LP branch (D1,W1)=(-1/xs,1-2/xs)/xs, Hunter branch (1-3/xs,0)/xs"""
    return (D0, xs, 1 / xs) + ((-1 / xs ** 2, (1 - 2 / xs) / xs) if lp else ((1 - 3 / xs) / xs, 0.))
LP0, HA0 = guess(0.8329, 2.341117), guess(838., 0.7391, False)
def path(eps, start=LP0, **k):
    """continuation in eps from the Newtonian solution"""
    us = []; out = {}
    for e in sorted(set(eps) | {0.}):
        g = start if not us else us[-1][1] if len(us) < 2 else us[-1][1] + (us[-1][1] - us[-2][1]) * (e - us[-1][0]) / (us[-1][0] - us[-2][0])
        p = Profile(float(e), g, **k); us.append((e, p.u)); out[e] = p
    return out

class Friedmann(Profile):
    """exact solution D=W=1/3 (GHJ E:FRIEDMANNINTRO); control case, no shooting"""
    def __init__(p, e, nc=16, ns=30, f=.02):
        p.e, p.nc, p.ns = e, nc, ns; p.xs = 3 ** (e / (1 - e)) / (1 / 3 + e)
        p.c = p.s = (S(np.r_[1 / 3, np.zeros(max(ns, 2 * nc) - 1)]),) * 2; p.c = tuple(S(q.c[:2 * nc]) for q in p.c); p.s = tuple(S(q.c[:ns]) for q in p.s)
        p.a0, p.a1 = f * p.xs, (1 - f) * p.xs; p.sc = coeffs(*p.sonic_args(), e); b1 = p.sc[1].c[1]; p.a = -b1 / p.sc[5].c[0]
    def __call__(p, x): return np.full((2, np.size(x)), 1 / 3)

def outer(p, xmax=1e3):
    """continue past the sonic point; returns (max of B on the right, W at xmax): B<0 means no second sonic point"""
    x0 = p.xs * 1.06; y0 = [q(x0 - p.xs) for q in p.s]
    s = solve_ivp(rhs, (x0, xmax), y0, method='DOP853', rtol=1e-11, atol=1e-14, args=(p.e,))
    return (Bden(s.t, *s.y, p.e).max(), s.y[1, -1]) if s.success else (np.nan, np.nan)

COLS = 'eps D0 xs W0 D1 W1 resid a kink_exponent lam_gauge rootA_minus_gauge winding max_phase_step n_contour n_colloc_Re_ge_0 colloc_gauge_err next_colloc_re next_colloc_im next_rootA_re next_rootA_im B_outer_max W_1000 seconds'.split()
GRID = [0, 1e-6, 1e-4, .001, .0025, .005, .0075, .01, .0105, .0125, .015, .0175, .02, .0225, .025, .0275, .03, .0325, .034, .035, .036, .037, .038, .04, .0425, .045, .0475, .05,
        .06, .07, .08, .09, .1, .105, .1175, .125, .15, .175, .2]   # .11 omitted: RLP meets Friedmann at eps=1/9
def scan(grid=GRID, fn=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scan.csv')):
    done = {float(r['eps']): [float(r[c]) for c in COLS[1:6]] for r in csv.DictReader(open(fn))} if os.path.exists(fn) else {}
    if not done: csv.writer(open(fn, 'w')).writerow(COLS)
    for e in grid:
        if e in done: continue
        t = time.time(); prev = sorted(k for k in done if k < e)[-2:]
        g = LP0 if not prev else done[prev[-1]]
        if len(prev) == 2: g = np.array(g) + (np.array(g) - done[prev[0]]) * (e - prev[1]) / (prev[1] - prev[0])
        p = Profile(e, g); assert abs(p.D0 - 1 / 3) > 1e-4, 'fell on Friedmann'; lg = (1 - e) / (1 + e); w = winding(p)
        good, _ = colloc_modes(p, re=-1.2); up = good[good.real >= 0]; lo = good[np.abs(good - lg) > 1e-3]   # lo: all modes except the gauge mode
        nx = lo[0] if lo.size else np.nan; nr = root(p, nx + .01) if lo.size else np.nan; o = outer(p)
        row = [e, *p.u, p.resid, p.a, 1 - 2 * p.a, lg, abs(root(p, lg + .03) - lg), w[0], w[1], w[2], up.size, np.abs(up - lg).min() if up.size else np.nan,
               np.real(nx), np.imag(nx), np.real(nr), np.imag(nr), *o, time.time() - t]
        with open(fn, 'a') as h: csv.writer(h).writerow([repr(float(v)) for v in row])
        done[e] = list(p.u); print(*('%.6g' % v for v in row), flush=True)

def check():
    """positive controls (literature values in NOTES.md 4)"""
    p = Profile(0., LP0); lg = 1.
    assert 2.3411172805 <= p.xs <= 2.34111728062 and .832832036 < p.D0 < .83290811, p.u                      # arXiv:2509.12435 enclosures
    assert abs(root(p, 1.05) - 1) < 1e-9 and round(winding(p)[0]) == 1 and colloc_modes(p)[0].size == 1
    P = path([.001, .004, .008, .01], HA0)
    assert abs(root(P[0], 9.4) - 9.463694625) < 2e-8 and round(winding(P[0])[0]) == 2                        # Zenodo 24445536 enclosure
    for e, l in ((.001, 9.39), (.008, 8.88), (.01, 8.75)):                                                   # gr-qc/0101064 Table IV
        c = colloc_modes(P[e], n=(60, 76))[0]; assert c.size == 2 and abs(c[0] - l) < .006 and abs(c[1] - (1 - e) / (1 + e)) < 1e-6
        assert abs(root(P[e], l) - c[0]) < 1e-6
    for e in (.01, .05, .15):                                                                                # Friedmann: fitted closed form, first order = gr-qc/0610042
        q = Friedmann(e); l = (1 - 9 * e) / (3 * (1 + e)); assert abs(root(q, l + .01) - l) < 1e-9 and round(winding(q)[0]) == (2 if l > 0 else 1)
    print('all checks pass')

if __name__ == '__main__':
    {'check': check, 'scan': scan}[sys.argv[1] if len(sys.argv) > 1 else 'check']()
