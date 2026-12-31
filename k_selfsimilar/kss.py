"""Interior k-self-similar background and mode function D(sigma).

Units Ric = 2 dphi dphi; r = e^{-s} R(z), phi = Phi(z) + k s, m = e^{-s} M(z), W = R Phi.
t = -z in [0,1]: center t=1, light cone t=0. th = t d/dt = z d/dz. q = 1-k^2, kap = k^2/q.
Modes are e^{sigma s}(r, W, m)(z); growth relative to the background means Re(sigma) > -1.
Light-cone side: double series in t^i S^j, S = t^kap.  Center side: Taylor series in x = 1-t.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import convolve2d


# ---------- series algebra ----------
def mul2(a, b):
    return convolve2d(a, b)[:a.shape[0], :a.shape[1]]

def inv2(a):  # needs a[0,1:] = 0
    b = np.zeros_like(a); b[0, 0] = 1 / a[0, 0]
    for _ in range(int(np.ceil(np.log2(a.shape[0]))) + 1):   # Newton
        e = -mul2(a, b); e[0, 0] += 2; b = mul2(b, e)
    return b

def shift(a, n):  # multiply by t^n
    b = np.zeros_like(a)
    if n >= 0: b[n:] = a[:a.shape[0] - n]
    else: b[:n] = a[-n:]
    return b

def mul1(a, b): return np.convolve(a, b)[:len(a)]

def inv1(a):
    b = np.zeros_like(a); b[0] = 1 / a[0]
    for n in range(1, len(a)): b[n] = -np.dot(a[1:n + 1], b[n - 1::-1][:n]) / a[0]
    return b


# ---------- background ----------
def center_background(k, N):
    """Taylor coefficients in x of R (R_x(0)=1) and F = dPhi/dx."""
    q = 1 - k * k
    R = np.zeros(N + 1); R[1] = 1
    F = np.zeros(N + 1); F[0] = k / (2 * q)
    n = np.arange(N + 1)
    geo = np.ones(N + 1)                       # 1/(1-x)
    d = lambda a: np.append(a[1:] * n[1:], 0)
    integ = lambda a: np.append(0, a[:-1] / n[1:])
    xm1 = np.zeros(N + 1); xm1[:2] = [-1, 1]
    for _ in range(N + 1):
        Rx = d(R); NN = q * mul1(xm1, Rx) - R; P = q * mul1(xm1, F); P[0] += k
        g = -mul1(mul1(R, mul1(P, P)), inv1(NN)) + q * mul1(mul1(R, xm1), mul1(mul1(F, F), inv1(Rx)))
        Rb = np.append(R[1:], 0); iRb = inv1(Rb); gb = np.append(g[1:], 0)
        rhs = k * k * Rx + mul1(mul1(gb, iRb), mul1(NN, Rx))
        Rn = integ(integ(-mul1(rhs, geo) / q)); Rn[1] += 1
        s = mul1(Rb, k * Rx - k * k * mul1(R, F))  # = R[...]/x
        R2F = integ(np.append(0, mul1(s, geo)[:-1]) / q)
        F = mul1(np.append(R2F[2:], [0, 0]), mul1(iRb, iRb))
        R = Rn
    return R, F

def galg(k, R, R1, Ph1):
    """g = mu/(1-mu) from the constraint; R1 = th R, Ph1 = th Phi."""
    q = 1 - k * k
    return -R * (k + q * Ph1) ** 2 / (q * R1 - R) + q * R * Ph1 ** 2 / R1

def bg_rhs(k, R, R1, Ph1):
    q = 1 - k * k; g = galg(k, R, R1, Ph1); N = q * R1 - R
    return R1, R1 * (1 + g * N / R) / q, (Ph1 - (2 * q * R1 * Ph1 + k * R1) / R) / q

def cone_background(k, r1, c, N):
    q = 1 - k * k; kap = k * k / q
    E = np.arange(N + 1)[:, None] + kap * np.arange(2 * N + 2)[None, :]
    z = np.zeros_like(E); R = z.copy(); R[0, 0] = 1; R[1, 0] = r1
    Ph = z.copy(); Ph[1, 0] = r1 / k; Ph[1, 1] = c
    LR = q * E * (E - 1); LP = E * (q * E - 1)
    fR = np.zeros_like(E, bool); fR[:2] = True
    fP = fR.copy()
    LR[fR] = 1; LP[fP] = 1
    full = (E, R, Ph, LR, LP, fR, fP)
    for n in range(3, N + 3):                  # row i is final after i passes; work on leading rows only
        n = min(n, N + 1); cut = (slice(n), slice(2 * n))
        e, r, p, lr, lp, fr, fp = (a[cut] for a in full)
        thR = e * r; thP = e * p; NN = q * thR - r; P = q * thP; P[0, 0] += k; iR = inv2(r)
        h = shift(thP, -1)
        g = -mul2(mul2(r, mul2(P, P)), inv2(NN)) + q * shift(mul2(mul2(r, mul2(h, h)), inv2(shift(thR, -1))), 1)
        G = mul2(mul2(g, NN), iR); G[0, 0] += 1 - q
        r[:] = np.where(fr, r, mul2(thR, G) / lr)
        thR = e * r
        p[:] = np.where(fp, p, -mul2(2 * q * mul2(thR, thP) + k * thR, iR) / lp)
    # recompute g from the final series
    thR = E * R; thP = E * Ph; NN = q * thR - R; P = q * thP; P[0, 0] += k; h = shift(thP, -1)
    g = -mul2(mul2(R, mul2(P, P)), inv2(NN)) + q * shift(mul2(mul2(R, mul2(h, h)), inv2(shift(thR, -1))), 1)
    return dict(E=E, R=R, Ph=Ph, g=g)

def ev2(a, t, kap):
    n, m = a.shape
    return t ** np.arange(n) @ a @ (t ** kap) ** np.arange(m)

class Background:
    def __init__(s, k2, N=14, Nc=50, xm=0.4, tm=0.1, rtol=1e-13):
        s.k2 = k2; s.k = k = np.sqrt(k2); s.q = q = 1 - k2; s.kap = kap = k2 / q
        s.N, s.Nc, s.xm, s.tm, s.rtol = N, Nc, xm, tm, rtol
        R, F = center_background(k, Nc)
        p = xm ** np.arange(Nc + 1); n = np.arange(Nc + 1)
        Rx = (R[1:] * n[1:]) @ p[:-1]
        Phx = np.append(0, F[:-1] / n[1:])
        y0 = [R @ p, (xm - 1) * Rx, (xm - 1) * (F @ p), Phx @ p]   # R, thR, thPhi, Phi-Phi_center
        f = lambda l, y: [*bg_rhs(k, y[0], y[1], y[2]), y[2]]
        l0 = np.log(1 - xm)
        a = solve_ivp(f, [l0, np.log(tm)], y0, method='DOP853', rtol=rtol, atol=1e-15).y[:, -1]
        te = 1e-6                                                  # guess for (r1, c) close to the cone
        b = solve_ivp(f, [l0, np.log(te)], y0, method='DOP853', rtol=1e-11, atol=1e-14).y[:, -1]
        r1 = b[1] / b[0] / te
        c0 = (b[2] / te - r1 / k) / te ** kap / (1 + kap)
        def res(p_):
            B = cone_background(k, p_[0], p_[1], N); E = B['E']
            Rm = ev2(B['R'], tm, kap)
            return [ev2(E * B['R'], tm, kap) / Rm - a[1] / a[0], ev2(E * B['Ph'], tm, kap) - a[2]]
        x = np.array([r1, c0]); f0 = np.array(res(x)); h = 1e-6     # chord-Newton with one refreshed Jacobian
        for it in range(8):
            if it in (0, 2):
                J = np.array([(np.array(res(x + h * e)) - np.array(res(x - h * e))) / (2 * h) for e in np.eye(2)]).T
            x = x - np.linalg.solve(J, f0); f0 = np.array(res(x))
            if np.abs(f0).max() < 1e-14: break
        s.match_res = np.abs(f0).max(); s.r1, s.c = x
        B = cone_background(k, s.r1, s.c, N); s.cone = B
        s.scale = ev2(B['R'], tm, kap) / a[0]                      # center solution -> R(0)=1
        s.Phc = ev2(B['Ph'], tm, kap) - a[3]                       # Phi at the center, Phi(0)=0
        s.Rc, s.Fc = R * s.scale, F
        s.y0 = np.array([y0[0] * s.scale, y0[1] * s.scale, y0[2], y0[3] + s.Phc])


# ---------- linear system: th y = (A0 + sigma A1) y, y = (r, th r, W, th W, m) ----------
def linmat(k, R, R1, Ph1, Ph):
    q = 1 - k * k; g = galg(k, R, R1, Ph1); mu = g / (1 + g); M = mu * R / 2; N = q * R1 - R
    W = R * Ph; S = R * Ph1; a = S / R1
    A0 = np.zeros((5, 5)); A1 = np.zeros((5, 5))
    om = 2 * N * R1 / (R * R * (1 - mu) ** 2); v = g * N * R1 / R ** 2
    X0 = np.array([-om * mu / 2 - v, q * g * R1 / R + g * N / R, 0, 0, om])
    X1 = np.array([g * R1 / R, 0, 0, 0, 0])
    A0[0, 1] = 1
    A0[1] = X0 / q; A1[1] = X1 / q; A1[1, 1] -= 1 / q
    A0[2, 3] = 1
    A0[3] = (Ph * X0 + np.array([-v * Ph, -k, v, 0, 0])) / q
    A1[3] = Ph * X1 / q; A1[3, 3] -= 1 / q
    Sh = np.array([W * R1 / R ** 2, -W / R, -R1 / R, 1, 0])
    A0[4] = (1 - mu) * (a * Sh + np.array([0, -a * a / 2, 0, 0, 0])) + a * S / R * np.array([M / R, 0, 0, 0, -1])
    return A0, A1

def constraint(k, sig, R, R1, Ph1, Ph, y):
    """u-constraint residual and V; y[...,5,n]."""
    q = 1 - k * k; g = galg(k, R, R1, Ph1); mu = g / (1 + g); M = mu * R / 2; N = q * R1 - R
    W = R * Ph; S = R * Ph1; a = S / R1; Q = R * (k + q * Ph1)
    A0, _ = linmat(k, R, R1, Ph1, Ph)
    thm = np.einsum('j,...jn->...n', A0[4], y)
    r, r1, w, w1, m = (y[..., i, :] for i in range(5))
    sg = np.asarray(sig)[..., None]; om = sg + 1
    Nh = sg * r + q * r1
    Qh = k * r + om * w + q * w1 - w * q * R1 / R - W * (om * r + q * r1) / R + W * q * R1 * r / R ** 2
    lhs = sg * m + q * thm
    rhs = (1 - mu) * (Q * Qh / N - Q * Q * Nh / N ** 2 / 2) + Q * Q / N * (-m / R + M * r / R ** 2)
    return lhs - rhs, -Q * Q / (N * R) + q * a * S / R

def center_T(bg):
    """x dY/dx = (Ta + sigma Tb) Y, Y = (r/x, th r, W/x, th W, m/x^2), Taylor coefficients in x."""
    k, q, Nc = bg.k, bg.q, bg.Nc
    R, F = bg.Rc, bg.Fc; n = np.arange(Nc + 1); m = mul1
    Phi = np.append(0, F[:-1] / n[1:]); Phi[0] = bg.Phc
    xm1 = np.zeros(Nc + 1); xm1[:2] = [-1, 1]; one = np.zeros(Nc + 1); one[0] = 1
    ix = -np.ones(Nc + 1)                                   # 1/(x-1)
    up = lambda a: np.append(0, a[:-1]); dn = lambda a: np.append(a[1:], 0)
    Rx = np.append(R[1:] * n[1:], 0); R1 = m(xm1, Rx); Ph1 = m(xm1, F)
    Rb = dn(R); iRb = inv1(Rb); N = q * R1 - R; P = q * Ph1 + k * one
    g = -m(m(R, m(P, P)), inv1(N)) + q * m(m(R, m(Ph1, Ph1)), inv1(R1))
    g[:2] = 0; gb = dn(g)
    omu = inv1(one + g); mu = m(g, omu); mub = m(gb, omu)
    ab = m(m(Rb, Ph1), inv1(R1)); NR = m(N, R1); iRb2 = m(iRb, iRb)
    Z = np.zeros(Nc + 1)
    Omx2 = 2 * m(m(NR, iRb2), m(one + g, one + g))          # om * x^2
    vx = m(m(gb, NR), iRb2)                                 # v * x
    X0 = [-m(Omx2, mub) / 2 - vx, m(m(gb, q * R1 + N), iRb), Z, Z, Omx2]
    X1 = [m(m(up(gb), R1), iRb), Z, Z, Z, Z]
    Ta = [[Z] * 5 for _ in range(5)]; Tb = [[Z] * 5 for _ in range(5)]
    Ta[0][0] = -one; Ta[0][1] = ix
    pre = up(ix) / q                                        # x/(q(x-1))
    for j in range(5):
        Ta[1][j] = m(pre, X0[j]); Tb[1][j] = m(pre, X1[j])
        Ta[3][j] = m(pre, m(Phi, X0[j])); Tb[3][j] = m(pre, m(Phi, X1[j]))
    Tb[1][1] = Tb[1][1] - pre; Tb[3][3] = Tb[3][3] - pre
    Ta[2][2] = -one; Ta[2][3] = ix
    Ta[3][0] = Ta[3][0] - m(pre, m(vx, Phi)); Ta[3][1] = Ta[3][1] - k * pre; Ta[3][2] = Ta[3][2] + m(pre, vx)
    Sh = [m(m(Phi, R1), iRb), -Phi, -m(R1, iRb), one, Z]    # th m/(x(x-1)) with a = x ab
    for j in range(5): Ta[4][j] = m(ix, m(omu, m(ab, Sh[j])))
    Ta[4][1] = Ta[4][1] - up(m(ix, m(omu, m(ab, ab)))) / 2
    aSR = m(ab, Ph1)                                        # a S / R = x * aSR
    Ta[4][0] = Ta[4][0] + up(m(ix, m(aSR, mu))) / 2
    Ta[4][4] = -2 * one - up(up(m(ix, aSR)))
    return np.array(Ta).transpose(2, 0, 1), np.array(Tb).transpose(2, 0, 1)

def center_solutions(bg, sig):
    if not hasattr(bg, 'T'): bg.T = center_T(bg)
    Ta, Tb = bg.T; Nc = bg.Nc; xm = bg.xm
    Y = np.zeros((Nc + 1, len(sig), 5, 2), complex)
    Y[0, :, 0, 0] = 1; Y[0, :, 1, 0] = -1; Y[0, :, 2, 1] = 1; Y[0, :, 3, 1] = -1
    s = sig[:, None, None]
    for n in range(1, Nc + 1):
        back = Y[n - 1::-1] if n > 1 else Y[:1]
        rhs = np.einsum('kab,ksbc->sac', Ta[1:n + 1], back) + s * np.einsum('kab,ksbc->sac', Tb[1:n + 1], back)
        Y[n] = np.linalg.solve(n * np.eye(5) - Ta[0] - s * Tb[0], rhs)
    y = np.einsum('n,nsbc->sbc', xm ** np.arange(Nc + 1), Y)
    y[:, 0] *= xm; y[:, 2] *= xm; y[:, 4] *= xm ** 2
    return y

def propagate(bg, sig, y, t0, t1, b0, rtol=1e-11):
    k = bg.k; sh = y.shape
    def f(l, Y):
        R, R1, P1, Ph = Y[:4].real; yy = Y[4:].reshape(sh)
        A0, A1 = linmat(k, R, R1, P1, Ph)
        d = np.einsum('ab,sbc->sac', A0, yy) + sig[:, None, None] * np.einsum('ab,sbc->sac', A1, yy)
        return np.concatenate([[*bg_rhs(k, R, R1, P1), P1], d.ravel()])
    Y = solve_ivp(f, [np.log(t0), np.log(t1)], np.concatenate([b0.astype(complex), y.ravel()]),
                  method='DOP853', rtol=rtol, atol=1e-14).y[:, -1]
    return Y[:4].real, Y[4:].reshape(sh)

def cone_coeffs(bg):
    k, q = bg.k, bg.q; B = bg.cone; E, R, Ph, g = B['E'], B['R'], B['Ph'], B['g']; m = mul2
    one = np.zeros_like(E); one[0, 0] = 1
    R1 = E * R; Ph1 = E * Ph; N = q * R1 - R; iR = inv2(R); iR2 = m(iR, iR)
    omu = inv2(one + g); mu = one - omu; NR = m(N, R1)
    om = 2 * m(m(NR, iR2), m(one + g, one + g)); v = m(m(g, NR), iR2)
    S = m(R, Ph1); a = m(shift(S, -1), inv2(shift(R1, -1))); aSR = m(a, Ph1); W = m(R, Ph)
    C = dict(X_r0=-m(om, mu) / 2 - v, X_r1=m(m(g, R1), iR), X_t=q * m(m(g, R1), iR) + m(m(g, N), iR) + k * k * one,
             X_m=om, v=v, Ph=Ph, vPh=m(v, Ph),
             m_r=m(omu, m(a, m(m(W, R1), iR2))) + m(aSR, mu) / 2,
             m_t=-m(omu, m(a, Ph)) - m(omu, m(a, a)) / 2, m_w=-m(omu, m(a, m(R1, iR))), m_w1=m(omu, a), m_m=-aSR)
    n1, J = E.shape; T = {}
    for n, c in C.items():                                  # T[i, j', j] = c[i, j-j']
        T[n] = np.zeros((n1, J, J))
        for d in range(J): T[n][:, np.arange(J - d), np.arange(d, J)] = c[:, d][:, None]
    return T

def outgoing(bg, sig):
    """Two outgoing solutions at t=tm, scaled by (sigma-k^2) and, for the second, by (1+sigma/q)."""
    if not hasattr(bg, 'CT'): bg.CT = cone_coeffs(bg)
    T = bg.CT; k, q, kap, tm = bg.k, bg.q, bg.kap, bg.tm
    E = bg.cone['E']; n1, J = E.shape; S = len(sig); s = sig[:, None, None]; sg = sig[:, None]
    r, r_, W, W_, M, X = (np.zeros((n1, S, 2, J), complex) for _ in range(6))   # r_ = th r, W_ = th W
    f = sig - k * k
    r[0, :, 0, 0] = f; W[0, :, 0, 0] = -k * f; W[0, :, 1, 0] = f * (1 + sig / q)
    r0, W0 = r[0, :, :, 0] / f[:, None], W[0, :, :, 0] / f[:, None]
    M[0, :, :, 0] = -(k * k * r0 + k * (sg + 1) * W0 + k * k * sg * r0 / 2) / (1 + k * k) - k ** 4 / 2 / (1 + k * k) * r0
    def cv(a, u, i, lo):                                    # sum_{i'=lo..i} T[a][i'] u[i-i']
        return sum(u[i - l] @ T[a][l] for l in range(lo, i + 1))
    for i in range(1, n1):
        Ei = E[i][None, None, :]
        x = cv('X_r0', r, i, 1) + s * cv('X_r1', r, i, 1) + cv('X_t', r_, i, 1) + cv('X_m', M, i, 1)
        r[i] = x / ((q * Ei + s + k * k) * Ei); r_[i] = Ei * r[i]
        X[i] = (q * Ei + s) * r_[i]
        w = -k * r_[i] + cv('Ph', X, i, 1) + cv('v', W, i, 1) - cv('vPh', r, i, 1)
        W[i] = w / ((q * Ei + s) * Ei); W_[i] = Ei * W[i]
        M[i] = (cv('m_r', r, i, 0) + cv('m_t', r_, i, 0) + cv('m_w', W, i, 0) + cv('m_w1', W_, i, 0) + cv('m_m', M, i, 1)) / Ei
    p1 = tm ** np.arange(n1); p2 = (tm ** kap) ** np.arange(J)
    e = lambda u: np.einsum('i,iscj,j->sc', p1, u, p2)
    return np.stack([e(r), e(r_), e(W), e(W_), e(M)], axis=1)

def D(bg, sig, full=False):
    """Mode function. Holomorphic for Re sigma > max(-2q, -2+k^2); zeros = modes."""
    sig = np.atleast_1d(np.asarray(sig, complex))
    b, yc = propagate(bg, sig, center_solutions(bg, sig), 1 - bg.xm, bg.tm, bg.y0)
    yo = outgoing(bg, sig)
    Y = np.concatenate([yc, yo], axis=2)
    c, V = constraint(bg.k, sig, *b, Y)
    d = np.linalg.det(Y[:, :4]) / ((sig - V) * (sig - bg.k2))
    if full: return d, np.abs(c) / np.abs(Y).max(axis=1), b, yc, yo
    return d
