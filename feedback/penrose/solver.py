"""Axisymmetric maximal vacuum data with one or two punctures, and their horizons.

Metric      g = psi^4 [ e^{2q}(d rho^2 + dz^2) + rho^2 d phi^2 ].
Extrinsic   twist potential omega (spin) and, optionally, axial Bowen-York momentum P (only with q = 0).
Constraint  Lap psi + (q_rr+q_zz) psi/4 + S psi^-7 = 0,  S = |d omega|^2/(16 rho^4) + Khat_P^2/8.
Coordinates prolate spheroidal, foci at the punctures z = +b (hole 1) and z = -b (hole 2), b = 1:
            z = x y, rho^2 = (x^2-1)(1-y^2), r1 = x-y, r2 = x+y, s = (x-1)/(x+1) in [0,1].
psi = 1 + mu1/(2 r1) + mu2/(2 r2) + (1-s) w(s,y); Gauss collocation in s and y.
"""
import numpy as np
import scipy.linalg as sl
from numpy.polynomial import chebyshev as C


# ---------- Kerr building blocks (quasi-isotropic, centred at one puncture) ----------
def kerr_fn():
    import sympy as sp
    r, c, M, a = sp.symbols('r c M a')
    R = r + M + (M**2 - a**2) / (4 * r)
    s2 = 1 - c**2
    Sig = R**2 + a**2 * c**2
    De = (r - (M**2 - a**2) / (4 * r))**2
    q = sp.log(Sig**2 / ((R**2 + a**2)**2 - De * a**2 * s2)) / 2
    # two-dimensional Laplacian in (r,theta), c = cos theta
    lap = sp.diff(q, r, 2) + sp.diff(q, r) / r + (s2 * sp.diff(q, c, 2) - c * sp.diff(q, c)) / r**2
    dw = -2 * a**3 * M * c * s2**2 / Sig          # omega_Kerr - omega_BowenYork
    out = [q, sp.diff(q, r), sp.diff(q, c), lap, sp.diff(dw, r), sp.diff(dw, c)]
    return sp.lambdify((r, c, M, a), out, 'numpy', cse=True)


_K = None


def kerr(r, c, M, a):
    global _K
    if _K is None:
        _K = kerr_fn()
    return [np.broadcast_to(np.asarray(v, float), np.shape(r)) for v in _K(r, c, M, a)]


# ---------- free functions ----------
def cheb2(c, t, y):
    """value and first and second derivatives of sum c_kl T_k(2t-1) T_l(y), t = 1/x"""
    T = 2 * t - 1
    d = lambda a, i, j: C.chebder(C.chebder(a, i, axis=0) if i else a, j, axis=1) if j else (C.chebder(a, i, axis=0) if i else a)
    ev = lambda i, j: 2.0**i * C.chebval2d(T, y, d(c, i, j))
    return ev(0, 0), ev(1, 0), ev(0, 1), ev(2, 0), ev(0, 2)


def q_extra(cq, x, y):
    """q = (x^2-1)(1-y^2)/x^4 * P(1/x, y); returns q, q_x, q_y, q_XX+q_RR"""
    t = 1 / x
    f, ft, fy, ftt, fyy = cheb2(cq, t, y)
    g, gt, gtt = t**2 - t**4, 2 * t - 4 * t**3, 2 - 12 * t**2
    h, hy, hyy = 1 - y * y, -2 * y, -2.
    q = g * h * f
    qt = h * (gt * f + g * ft)
    qtt = h * (gtt * f + 2 * gt * ft + g * ftt)
    qy = g * (hy * f + h * fy)
    qyy = g * (hyy * f + 2 * hy * fy + h * fyy)
    qx = -t**2 * qt
    qxx = t**4 * qtt + 2 * t**3 * qt
    return q, qx, qy, (x * x - 1) * qxx + x * qx + h * qyy - y * qy


def w_extra(cw, x, y):
    """omega correction (1-1/x^2)^2 (1-y^2)^2 P(1/x,y): zero on the axis, so J is unchanged"""
    t = 1 / x
    f, ft, fy, _, _ = cheb2(cw, t, y)
    g, gt = (1 - t * t)**2, -4 * t * (1 - t * t)
    h, hy = (1 - y * y)**2, -4 * y * (1 - y * y)
    return -t * t * h * (gt * f + g * ft), g * (hy * f + h * fy)


class Data:
    """p: dict mu1 mu2 J1 J2; optional kerr1=(M,a), kerr2=(M,a) (then J=aM and q,omega are superposed Kerr),
    cq, cw coefficient matrices, P1, P2 axial momenta (q must vanish)."""

    def __init__(s, p, ns=28, ny=28):
        s.p = p
        s.ns, s.ny = ns, ny
        S = (np.cos(np.pi * (np.arange(ns) + .5) / ns) + 1) / 2
        Y = np.cos(np.pi * (np.arange(ny) + .5) / ny)
        s.Ss, s.Ys = S, Y
        Vs = C.chebvander(2 * S - 1, ns - 1); Vy = C.chebvander(Y, ny - 1)
        s.iVs, s.iVy = np.linalg.inv(Vs), np.linalg.inv(Vy)
        I = np.eye(ns)
        d1 = 2 * C.chebval(2 * S - 1, C.chebder(I)).T @ s.iVs
        d2 = 4 * C.chebval(2 * S - 1, C.chebder(I, 2)).T @ s.iVs
        I = np.eye(ny)
        e1 = C.chebval(Y, C.chebder(I)).T @ s.iVy
        e2 = C.chebval(Y, C.chebder(I, 2)).T @ s.iVy
        # (1-s)^2 (s u_s)_s / (1-s) with u = (1-s) w
        D = np.diag
        As = D((1 - S)) @ (D(S * (1 - S)) @ d2 - 2 * D(S) @ d1 + D(1 - S) @ d1 - np.eye(ns))
        Ay = D(1 - Y**2) @ e2 - 2 * D(Y) @ e1
        L = np.kron(As, np.eye(ny)) + np.kron(np.eye(ns), Ay)
        s_, y = np.meshgrid(S, Y, indexing='ij')
        x = (1 + s_) / (1 - s_)
        lapq, Sr = s.sources(x, y)
        s.base = (1 + p['mu1'] / (2 * (x - y)) + p['mu2'] / (2 * (x + y))).ravel()
        om = (1 - s_).ravel(); lapq = lapq.ravel() / 4; Sr = Sr.ravel()
        w = np.zeros(ns * ny)
        for it in range(40):
            psi = s.base + om * w
            if psi.min() <= 0: raise ValueError('psi<=0')
            F = L @ w + (lapq * psi + Sr * psi**-7) / om
            J = L + D(lapq - 7 * Sr * psi**-8)
            dw = sl.solve(J, -F, check_finite=False)
            lam = 1.
            while (s.base + om * (w + lam * dw)).min() <= 0.2 * psi.min() and lam > 1e-3: lam /= 2
            w = w + lam * dw
            if np.abs(dw).max() < 1e-11: break
        else:
            raise ValueError('no convergence')
        if (s.base + om * w).min() <= 0: raise ValueError('psi<=0')
        s.c = s.iVs @ w.reshape(ns, ny) @ s.iVy.T
        at_inf = C.chebval(1., s.c)                 # chebyshev series in y of w(s=1,y)
        s.M = p['mu1'] + p['mu2'] + 4 * at_inf[0]
        s.Merr = 4 * np.abs(at_inf[1:]).sum()      # must vanish: w(1,y) is constant
        s.J = p['J1'] + p['J2']

    dt = .5                                        # step of the inward flow; a large step can jump over a new horizon

    switch = 1e-2                                  # residual at which the flow hands over to Newton

    def sources(s, x, y):
        """returns b^2(x^2-y^2) * (q_rr+q_zz) and b^2(x^2-y^2) * S"""
        p = s.p
        X2, Y2 = x * x - 1, 1 - y * y
        r1, r2 = x - y, x + y
        c1, c2 = (x * y - 1) / r1, (x * y + 1) / r2
        s1, s2 = X2 * Y2 / r1**2, X2 * Y2 / r2**2
        c1x, c1y = Y2 / r1**2, X2 / r1**2
        c2x, c2y = -Y2 / r2**2, X2 / r2**2
        wx = -6 * (p['J1'] * s1 * c1x + p['J2'] * s2 * c2x)
        wy = -6 * (p['J1'] * s1 * c1y + p['J2'] * s2 * c2y)
        lq = 0 * x
        for k, r, c, cx, cy, rx, ry in (('kerr1', r1, c1, c1x, c1y, 1, -1), ('kerr2', r2, c2, c2x, c2y, 1, 1)):
            if p.get(k) is not None:
                _, _, _, lap, dr, dc = kerr(r, c, *p[k])
                lq = lq + lap * (x * x - y * y)
                wx = wx + dr * rx + dc * cx; wy = wy + dr * ry + dc * cy
        if p.get('cq') is not None: lq = lq + q_extra(p['cq'], x, y)[3]
        if p.get('cw') is not None:
            a, b = w_extra(p['cw'], x, y); wx = wx + a; wy = wy + b
        S = (X2 * wx**2 + Y2 * wy**2) / (16 * X2**2 * Y2**2)
        if p.get('P1') or p.get('P2'):
            Kzz, Krr, Kpp, Krz = s.KP(np.sqrt(X2 * Y2), x * y)
            S = S + (x * x - y * y) * (Kzz**2 + Krr**2 + Kpp**2 + 2 * Krz**2) / 8
        return lq, S

    def KP(s, rho, z):
        """conformal Bowen-York boost part, components zz, rho rho, phi phi, rho z"""
        o = [0, 0, 0, 0]
        for P, z0 in ((s.p.get('P1', 0) or 0, 1.), (s.p.get('P2', 0) or 0, -1.)):
            r = np.hypot(rho, z - z0); n, m = (z - z0) / r, rho / r; f = 1.5 * P / r**2
            o[0] = o[0] + f * (2 * n - (1 - n * n) * n)
            o[1] = o[1] + f * (-(1 - m * m) * n)
            o[2] = o[2] + f * (-n)
            o[3] = o[3] + f * (m + n * m * n)
        return o

    def fields(s, rho, z):
        """ln F0 = 4 ln psi + q (area weight without rho) and its rho,z gradient; psi, q"""
        r1, r2 = np.hypot(rho, z - 1), np.hypot(rho, z + 1)
        x, y = np.maximum((r1 + r2) / 2, 1 + 1e-15), (r2 - r1) / 2
        x_r, x_z = (rho / r1 + rho / r2) / 2, ((z - 1) / r1 + (z + 1) / r2) / 2
        y_r, y_z = (rho / r2 - rho / r1) / 2, ((z + 1) / r2 - (z - 1) / r1) / 2
        S = (x - 1) / (x + 1)
        Vs, Vy = C.chebvander(2 * S - 1, s.ns - 1), C.chebvander(y, s.ny - 1)
        dc_s = np.zeros_like(s.c); dc_s[:-1] = 2 * C.chebder(s.c)
        dc_y = np.zeros_like(s.c); dc_y[:, :-1] = C.chebder(s.c, axis=1)
        ev = lambda c: np.einsum('ij,jk,ik->i', Vs, c, Vy)
        w, ws, wy = ev(s.c), ev(dc_s), ev(dc_y)
        m1, m2 = s.p['mu1'], s.p['mu2']
        psi = 1 + m1 / (2 * r1) + m2 / (2 * r2) + (1 - S) * w
        ux = (-w + (1 - S) * ws) * 2 / (x + 1)**2
        uy = (1 - S) * wy
        gr = -m1 * rho / (2 * r1**3) - m2 * rho / (2 * r2**3) + ux * x_r + uy * y_r
        gz = -m1 * (z - 1) / (2 * r1**3) - m2 * (z + 1) / (2 * r2**3) + ux * x_z + uy * y_z
        q = 0 * rho; q_r = 0 * rho; q_z = 0 * rho
        for k, r, z0 in (('kerr1', r1, 1.), ('kerr2', r2, -1.)):
            if s.p.get(k) is not None:
                c = (z - z0) / r
                Q, Qr, Qc = kerr(r, c, *s.p[k])[:3]
                q = q + Q
                q_r = q_r + Qr * rho / r - Qc * c * rho / r**2
                q_z = q_z + Qr * c + Qc * (1 - c * c) / r
        if s.p.get('cq') is not None:
            Q, Qx, Qy, _ = q_extra(s.p['cq'], x, y)
            q = q + Q; q_r = q_r + Qx * x_r + Qy * y_r; q_z = q_z + Qx * x_z + Qy * y_z
        return 4 * np.log(psi) + q, 4 * gr / psi + q_r, 4 * gz / psi + q_z, psi, q

    # ---------- horizons ----------
    def surface(s, zc, r0, sign=0, n=40, tol=1e-9, rmin=0., verbose=False):
        """star-shaped r(theta)=sum a_k cos(k theta) about (0,zc). sign=0: minimal; +-1: future/past MOTS (P data).
        Flow inward from r0, then Newton. Returns (area, r(theta) coefficients) or None."""
        th = np.pi * (np.arange(n) + .5) / n
        k = np.arange(n)
        ck, sk = np.cos(np.outer(th, k)), np.sin(np.outer(th, k))
        iV = np.linalg.inv(ck)
        D1, D2 = -sk * k, -ck * k * k
        st, ct = np.sin(th), np.cos(th)

        def res(a):
            return resp(ck @ a, D1 @ a, D2 @ a)

        def resp(r, rp, rpp):
            l = np.sqrt(r * r + rp * rp)
            nr, nz = (r * st - rp * ct) / l, (r * ct + rp * st) / l
            rho, z = r * st, zc + r * ct
            _, gr, gz, psi, _ = s.fields(rho, z)
            kap = (r * r + 2 * rp * rp - r * rpp) / l**3
            H = kap + nr / rho + nr * gr + nz * gz
            if sign:
                Kzz, Krr, Kpp, Krz = s.KP(rho, z)
                Knn = Krr * nr * nr + Kzz * nz * nz + 2 * Krz * nr * nz
                H = H - sign * Knn * psi**-4      # tr_S K = -K(n,n); K = psi^-2 Khat; theta = psi^-2(H - sign psi^-4 Knn)
            return H * l * l / r                   # scaled to order one
        # preconditioner: linearised operator of the round sphere, -d2 - cot d + 1
        P = -D2 - (ct / st)[:, None] * D1 + ck
        a = np.zeros(n); a[0] = r0
        dt = s.dt
        s.why = 'converged'
        for it in range(3000):
            R = res(a)
            m = np.abs(R).max()
            if not np.isfinite(m): s.why = 'nan'; return None
            if m < s.switch: break
            a = a - dt * np.linalg.solve(P, R * a[0])
            rr = ck @ a
            if rr.min() <= rmin: s.why = 'crossed'; return None
        else:
            s.why = 'stalled'; return None
        for it in range(15):
            R = res(a); m = np.abs(R).max()
            if m < tol: break
            v, e = [ck @ a, D1 @ a, D2 @ a], 1e-6     # the residual depends pointwise on r, r', r''
            J = 0
            for i, B in enumerate((ck, D1, D2)):
                vp, vm = list(v), list(v); vp[i] = v[i] + e; vm[i] = v[i] - e
                J = J + ((resp(*vp) - resp(*vm)) / (2 * e))[:, None] * B
            a = a - np.linalg.solve(J, R)
            if (ck @ a).min() <= rmin: s.why = 'newton crossed'; return None
        else:
            s.why = 'newton stalled'; return None
        g, wq = np.polynomial.legendre.leggauss(3 * n)
        t = np.arccos(g)
        r, rp = np.cos(np.outer(t, k)) @ a, -np.sin(np.outer(t, k)) @ (k * a)
        F = np.exp(s.fields(r * np.sin(t), zc + r * np.cos(t))[0])
        return 2 * np.pi * np.sum(wq * F * r * np.sqrt(r * r + rp * rp)), a

    def horizon(s, sign=0, n=40):
        """outermost horizon: one surface around both punctures if it exists, else one per puncture.
        Returns (total area, 'common'|'separate', surfaces) or None."""
        two = s.p['mu2'] > 0 or s.p['J2'] != 0
        big = 1.5 * (1 + s.M)
        if two:
            nc = max(n, 72)                        # a small hole near the rim makes a narrow bump: needs many modes
            s.switch = 1e-3; h = s.surface(0., big, sign, nc); s.switch = 1e-2
            if h is not None and abs(np.sum(h[1])) > 1 and abs(np.sum(h[1] * (-1.)**np.arange(nc))) > 1:
                return h[0], 'common', [h]
            if h is None and s.why != 'crossed': raise ValueError('common horizon unresolved: ' + s.why)
            out = []
            for zc, m, mo in ((1., s.p['mu1'], s.p['mu2']), (-1., s.p['mu2'], s.p['mu1'])):
                h = s.surface(zc, min(1.4 * max(m, .02) / 2, 1.6), sign, n)
                if h is None: return None
                out.append(h)
            return out[0][0] + out[1][0], 'separate', out
        h = s.surface(1., big, sign, n)
        return None if h is None else (h[0], 'common', [h])


def bound(A, J):
    """smallest M^2 that weak censorship allows: Kerr formula on the branch A >= 8 pi |J|"""
    A = max(A, 8 * np.pi * abs(J))
    return A / (16 * np.pi) + 4 * np.pi * J * J / A if A > 0 else 0.


def margin(d, h):
    """1 - bound/M^2 (negative = violation) for the rotating inequality, and the plain one"""
    return 1 - bound(h[0], d.J) / d.M**2, 1 - h[0] / (16 * np.pi * d.M**2)


if __name__ == '__main__':
    base = dict(mu1=1., mu2=0., J1=0., J2=0.)
    print('Schwarzschild'); d = Data(base); h = d.horizon(); print(d.M, h[0] / (16 * np.pi), margin(d, h))
    print('Kerr: exact M=1, margin 0')
    for a in (.5, .9):
        for n in (20, 28, 40):
            p = dict(mu1=np.sqrt(1 - a * a), mu2=0., J1=a, J2=0., kerr1=(1., a))
            d = Data(p, n, n); h = d.horizon()
            rp = 1 + np.sqrt(1 - a * a)
            print(a, n, d.M - 1, h[0] / (8 * np.pi * rp) - 1, margin(d, h))
    print('Brill-Lindquist two holes')
    for mu in (.5, 1.5):
        for n in (20, 28, 40):
            d = Data(dict(mu1=mu, mu2=mu, J1=0, J2=0), n, n); h = d.horizon(); print(mu, n, d.M, h[:2], margin(d, h))
    print('one boosted puncture, Karkowski-Malec m1=4 P=2: E^2-P^2 -> m=4.122407, mA=4.11093771')
    for n in (20, 28, 40):
        d = Data(dict(mu1=4., mu2=0., J1=0, J2=0, P1=2.), n, n)
        for sg in (1, -1):
            h = d.horizon(sg); print(n, sg, np.sqrt(d.M**2 - 4), h and np.sqrt(h[0] / 16 / np.pi), d.Merr)
