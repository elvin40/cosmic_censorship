"""Interval-in-k certificate (pilot). Encloses the amplitude determinant D(sigma(k^2); k^2), sigma = -1 + tau k^2,
for ALL k^2 in [mid - w, mid + w].  Usage: cert_iv.py MID W TAU [D] [L_END]   (rationals; e.g. 1/10 1/2000 3/2 6 -20)
           cert_iv.py test                                                   (float check of the adapted field)
Every state quantity is a Taylor model in eps = k^2 - mid: a polynomial of degree <= D with Arb-ball coefficients such that
for every real eps in [-w, w] the true value equals sum c_j eps^j for some c_j in the balls (class E). Lemmas: IV_NOTES.md."""
import sys, os, json, time, math
from functools import reduce
from flint import arb, acb, arb_series, fmpq, ctx
from fields import center, to_bulk, bulk

PREC, P_ORD, X0, X1, N_TAY, THETA, S_MAX = 256, 40, fmpq(1, 32), fmpq(1, 4), 26, 0.25, 0.5
NCOL, DIM, CR, CY, Y_FL, Y_FB = 2, 13, 0.2, 0.3, 0.3, 0.1
ctx.prec = PREC
up = lambda a: abs(a).abs_upper() if isinstance(a, acb) else a.abs_upper()
sq = lambda rad: acb(arb(0, rad), arb(0, rad))
amax = lambda xs: reduce(arb.max, xs)
S = lambda a: a.str(25)

class Dual:                                                                      # forward-mode derivative over acb (copied from cert.py)
    def __init__(s, v, d): s.v, s.d = v, d
    @staticmethod
    def lift(o, n): return o if isinstance(o, Dual) else Dual(acb(o), [acb(0)]*n)
    def __add__(s, o): o = Dual.lift(o, len(s.d)); return Dual(s.v + o.v, [a + b for a, b in zip(s.d, o.d)])
    def __mul__(s, o): o = Dual.lift(o, len(s.d)); return Dual(s.v*o.v, [a*o.v + s.v*b for a, b in zip(s.d, o.d)])
    def __neg__(s): return Dual(-s.v, [-a for a in s.d])
    def __sub__(s, o): return s + (-Dual.lift(o, len(s.d)))
    def __rsub__(s, o): return (-s) + o
    def inv(s): i = 1/s.v; return Dual(i, [-a*i*i for a in s.d])
    def __truediv__(s, o): return s*Dual.lift(o, len(s.d)).inv()
    def __rtruediv__(s, o): return s.inv()*o
    __radd__, __rmul__ = __add__, __mul__

def horner(c, x):
    r = 0*x
    for a in reversed(c): r = r*x + a
    return r

class E:
    """Taylor model in eps. c[j] are balls (arb) or ball series (arb_series). ABS: absorb truncated terms into c[0] (Lemma T)."""
    D, WB, ABS = 0, [arb(1)], True
    __slots__ = ('c',)
    def __init__(s, c): s.c = c
    @staticmethod
    def setup(d, w, absorb=True):
        E.D, E.ABS = d, absorb
        E.WB = [arb(1)] + [arb(0, (arb(w)**n).abs_upper()) for n in range(1, 2*d + 2)]   # WB[n] = [-w^n, w^n]
    def __add__(s, o):
        if not isinstance(o, E): return E([s.c[0] + o] + s.c[1:])
        a, b = (s.c, o.c) if len(s.c) >= len(o.c) else (o.c, s.c)
        return E([x + b[i] if i < len(b) else x for i, x in enumerate(a)])
    __radd__ = __add__
    def __neg__(s): return E([-x for x in s.c])
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, E): return E([a*o for a in s.c])
        a, b = s.c, o.c; d = E.D; n = len(a) + len(b) - 1; r = [None]*n
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                t = ai*bj; r[i + j] = t if r[i + j] is None else r[i + j] + t
        if n > d + 1:
            if E.ABS:
                ex = r[d + 1]*E.WB[d + 1]
                for m in range(d + 2, n): ex = ex + r[m]*E.WB[m]
                r[0] = r[0] + ex
            r = r[:d + 1]
        return E(r)
    __rmul__ = __mul__
    def inv(s):
        b = s.c; d = E.D; i0 = 1/b[0]; r = [i0]
        for j in range(1, d + 1):
            acc = None
            for m in range(1, min(j, len(b) - 1) + 1):
                t = b[m]*r[j - m]; acc = t if acc is None else acc + t
            if acc is None: break
            r.append(-(acc*i0))
        if E.ABS and len(b) > 1:                                                  # b * r = 1 + delta, delta in ex
            ex = None
            for i in range(1, len(b)):
                for j in range(max(d + 1 - i, 0), len(r)):
                    t = b[i]*r[j]*E.WB[i + j]; ex = t if ex is None else ex + t
            if ex is not None: f = 1/(1 + ex); r = [x*f for x in r]
        return E(r)
    def __truediv__(s, o): return s*o.inv() if isinstance(o, E) else E([a/o for a in s.c])
    def __rtruediv__(s, o): return s.inv()*o
    def iv(s): return reduce(lambda x, y: x + y, [a*E.WB[j] for j, a in enumerate(s.c)])   # enclosure over eps in [-w, w]
    def pad(s): return E(s.c + [arb(0)]*(E.D + 1 - len(s.c)))
    def iv_fine(s, n=64):                                                        # tighter range: union of Horner values on n pieces of [-w, w]
        w = E.WB[1].abs_upper(); out = None
        for i in range(n):
            x = (arb(2*i + 1)/n - 1)*w + arb(0, (w/n).abs_upper()); v = horner(s.c, x)
            out = v if out is None else out.union(v)
        return out

def Eexp(b, K=None):
    """exp of an E with arb coefficients (Lemma T3)."""
    K = K or E.D + 10
    b0 = b.c[0]; c = E([arb(0)] + b.c[1:]); C = sum((up(x)*E.WB[j].abs_upper() for j, x in enumerate(b.c) if j), arb(0))
    assert C < 1
    s = E([arb(1)]); term = E([arb(1)])
    for n in range(1, K + 1): term = term*c*(arb(1)/n); s = s + term
    return (s + arb(0, up(C**(K + 1)/arb(math.factorial(K + 1))*C.exp())))*b0.exp()

def k_of(mid, w, base):
    """E for k = sqrt(mid + eps). base = ball of the expansion point (mid for the Taylor model, [mid +- w] for Lagrange tails)."""
    d = E.D; b = fmpq(1); co = []
    for j in range(d + 1):
        co.append(base.sqrt()*arb(b)/base**j); b = b*(fmpq(1, 2) - j)/(j + 1)
    if E.ABS and d >= 0 and w > 0:
        x = arb(w)/arb(mid); assert x < 1
        co[0] = co[0] + arb(0, up(arb(mid).sqrt()*x**(d + 1)/(1 - x)))            # |binom(1/2, j)| <= 1
    return E(co)

def params(k2, tau, k):
    q = 1 - k2; iq = 1/q; sig = tau*k2 - 1; kap = k2*iq
    return dict(k=k, q=q, iq=iq, ik=1/k, sig=sig, kap=kap, k2=k2, e1=-(sig + k2)*iq, e2=-sig*iq)

def fcone(p, U, ex, ncol=NCOL):
    """Adapted field. U = (rhoh, H, [r, p1, psi, p2, m]*ncol): rho = rhoh T, th r = p1 S1, psi = W - Phi r,
    th W - Phi th r - (th r)/k = p2 S2.  ex = (T, S1, S2, A1, A2, B12) = exp(a l), a = (1, e1, e2, 1-e1, 1-e2, 1-kap)."""
    k, q, iq, ik, sig, kap = p['k'], p['q'], p['iq'], p['ik'], p['sig'], p['kap']
    rh, H = U[:2]; T, S1, S2, A1, A2, B12 = ex
    rho = rh*T; HH = H*H; kH = k*H
    out = [-(rh*rho*(1 + 2*kH + HH)), kap*(H - ik) + rho*H*(HH + 2*kH - 1)]
    w1 = 1 - q*rho; iw = 1/w1; P = k + q*rho*H
    g = P*P*iw + q*HH*rho; g1 = 1 + g; ig = 1/g1
    gam = (2*q*kH + q*q*rho*HH + k*k*q)*iw + q*HH
    cR = w1*g*(2 + g) + sig*g; cM = 2*w1*g1*g1; dg = 2*q*g - gam
    c1 = rho*dg*iq; c2 = B12*rh*(dg*ik + q*H); c3 = g*w1*rh*A2; rA1 = rh*A1*iq; rA2 = rh*A2*ik
    Hig = H*ig; c5 = HH*ig/2; c6 = HH*rho; c7 = g*ig/2; rH = rho*H
    for c in range(ncol):
        r, p1, ps, p2, m = U[2 + 5*c:7 + 5*c]
        Jr = cR*r - cM*m; r_ = p1*S1; y4 = p2*S2 + r_*ik
        out += [r_, rA1*Jr + p1*c1, y4 - rH*r, -(rA2*Jr + c2*p1 + c3*ps)*iq, Hig*(y4 - rho*ps) - c5*r_ + c6*(c7*r - m)]
    return out

def solveE(A, b):
    """Gaussian elimination without pivoting over E (arb coefficients)."""
    n = len(b); A = [row[:] for row in A]; b = b[:]
    for i in range(n):
        ip = A[i][i].inv()
        for r in range(i + 1, n):
            if all(x.contains(0) and x.rad() == 0 for x in A[r][i].c): continue
            f = A[r][i]*ip
            for c in range(i + 1, n): A[r][c] = A[r][c] - f*A[i][c]
            b[r] = b[r] - f*b[i]
    x = [None]*n
    for i in reversed(range(n)):
        s = b[i]
        for c in range(i + 1, n): s = s - A[i][c]*x[c]
        x[i] = s*A[i][i].inv()
    return x

def center_coeffs(p):
    """Taylor coefficients in x of the center-regular solution, as E (arb coefficients). co[i][n]."""
    k, q, sig = p['k'], p['q'], p['sig']; d = E.D
    one = E([arb(1)]); zero = E([arb(0)])
    v0 = [one, k/(2*q), zero, one, -one, zero, zero, zero, zero, zero, one, -one, zero]
    co = [[a.pad()] for a in v0]
    def F(n):
        ctx.cap = n + 1
        V = [E([arb_series([cn.c[j] for cn in col]) for j in range(d + 1)]) for col in co]
        f = center(k, q, sig, arb_series([0, 1]), V, NCOL)
        return [E([(fj[n] if isinstance(fj, arb_series) else (fj if n == 0 else arb(0))) for fj in fi.pad().c]) for fi in f]
    f0 = F(0); assert all(x.contains(0) for fi in f0 for x in fi.c)             # F(0, v0) = 0 (order 0; exact check is in constraint_cert.py)
    f1 = F(1); J = [[None]*DIM for _ in range(DIM)]
    for j in range(DIM):
        co[j].append(one.pad()); fj = F(1); co[j].pop()
        for i in range(DIM): J[i][j] = fj[i] - f1[i]
    for n in range(1, P_ORD + 1):
        c = F(n)
        sol = solveE([[(n if i == j else 0) - J[i][j] for j in range(DIM)] for i in range(DIM)], c)
        for i in range(DIM): co[i].append(sol[i].pad())
    ctx.cap = 10**6
    return co

def lemma_C(k, q, sig, co):
    """Copied from cert.center_start: remainder of the truncated center series; k, q, sig, co are balls valid on the k^2-interval."""
    x1 = sq(arb(X1)); vp = [horner(c, x1) for c in co]; dvp = [horner([j*c[j] for j in range(1, len(c))], x1) for c in co]
    Fv = center(k, q, sig, x1, vp, NCOL)
    delta = up(amax([up(x1*dd - f) for dd, f in zip(dvp, Fv)])*(arb(X0)/arb(X1))**(P_ORD + 1))
    x0 = sq(arb(X0)); n = DIM
    vt = [Dual(horner(c, x0) + sq(delta), [acb(int(i == j)) for j in range(n)]) for i, c in enumerate(co)]
    Lip = amax([sum(up(dd) for dd in f.d) for f in center(k, q, sig, x0, vt, NCOL)])
    assert Lip < P_ORD, 'Lemma C: contraction fails'
    return up(delta/(P_ORD + 1 - Lip)), Lip

def start(mid, w, tau, d):
    """Taylor model of the adapted state at x = X0, valid for k^2 in [mid - w, mid + w]."""
    X = arb(X0); xp = [X**n for n in range(P_ORD + 1)]
    val = lambda co: [reduce(lambda a, b: a + b, [c*xp[n] for n, c in enumerate(col)]) for col in co]
    E.setup(d, w)                                                                # absorbing arithmetic: co[i][n] enclose the exact coefficients for every eps
    p = params(E([arb(mid), arb(1)]) if w > 0 else E([arb(mid)]), tau, k_of(mid, w, arb(mid)))
    co = center_coeffs(p)
    wb = arb(0, arb(w).abs_upper()) if w > 0 else arb(0); k2iv = arb(mid) + wb
    err, Lip = lemma_C(k2iv.sqrt(), 1 - k2iv, tau*k2iv - 1, [[c.iv() for c in col] for col in co])
    v = [x + arb(0, err) for x in val(co)]
    B = to_bulk(X, v, NCOL); l0 = (1 - X).log()
    U = [B[0]*(-l0).exp(), B[1]]
    S1i, S2i = Eexp(-p['e1']*l0), Eexp(-p['e2']*l0)
    for c in range(NCOL):
        r, r_, W, W_, m = B[3 + 5*c:8 + 5*c]
        U += [r, r_*S1i, W - B[2]*r, (W_ - B[2]*r_ - r_*p['ik'])*S2i, m]
    return p, [u.pad() for u in U], dict(order=P_ORD, lipschitz=S(Lip), start_error=S(err))

EXPS = lambda p: [None, p['e1'], p['e2'], 1 - p['e1'], 1 - p['e2'], 1 - p['kap']]   # None = exponent 1 (T)

def radii(mid, x):
    rad = [CR*abs(mid[0]), CR*abs(mid[1])]
    for c in range(NCOL):
        w = (x, 1, x, 1, x*x); nrm = max(abs(mid[2 + 5*c + i])/w[i] for i in range(5))
        rad += [CY*(abs(mid[2 + 5*c + i]) + (Y_FL, Y_FB)[i % 2]*w[i]*nrm) for i in range(5)]
    return rad

def step(p, piv, aiv, pw, U, l):
    """One Taylor step in l with a rigorous remainder, uniform in eps (Lemma P'). U: list of E(arb). Returns (U_new, h)."""
    d = E.D; Uiv = [u.iv() for u in U]
    x = 1 - float(l.exp().mid()); rad = [arb(r) for r in radii([float(a.mid()) for a in Uiv], x)]
    smax = min(S_MAX, 0.4*abs(float(l.mid())))                                   # s-disc for the explicit exponentials; stays away from l = 0
    lb = acb(l) + sq(arb(smax))
    exb = [lb.exp()] + [(a*lb).exp() for a in aiv[1:]]
    Fb = fcone(piv, [acb(a) + sq(r) for a, r in zip(Uiv, rad)], exb)
    rc = min(smax, min(float((r/up(f)).lower()) for r, f in zip(rad, Fb)))*(1 - 1e-9)
    assert rc > 0
    h = -THETA*rc*0.999
    ex0 = [l.exp()] + [Eexp(a*l) for a in EXPS(p)[1:]]
    exs = [e0*es for e0, es in zip(ex0, pw)]                                     # exp(a (l + s)) as E of series in s
    co = [[u] for u in U]
    for n in range(N_TAY):
        ctx.cap = n + 1
        V = [E([arb_series([cn.c[j] for cn in col]) for j in range(d + 1)]) for col in co]
        f = fcone(p, V, exs)
        for i in range(len(U)): co[i].append(E([fj[n]/(n + 1) for fj in f[i].pad().c]))
    ctx.cap = 10**6
    th = arb(abs(h))/arb(rc); tail = th**(N_TAY + 1)/(1 - th); hh = arb(h)
    out = []
    for col, r in zip(co, rad):
        c = [horner([cn.c[j] for cn in col], hh) for j in range(d + 1)]
        c[0] = c[0] + arb(0, up(r*tail)); out.append(E(c))
    return out, h

def cone(p, piv, U, l, sig_hull=None):
    """Lemma K with constants evaluated on the k^2-interval (copied from cert.cone), amplitudes in E arithmetic."""
    k, q = piv['k'], piv['q']; s = piv['sig'] if sig_hull is None else sig_hull
    T = l.exp(); Uiv = [u.iv() for u in U]
    rho = Uiv[0]*T; H = Uiv[1]; kap = piv['kap']
    assert rho < 0
    eps = up(rho)
    De = up(H - 1/k); B = De*arb('1.001') + arb('1e-9'); Hb = arb(1/k) + arb(0, B)
    assert Hb > 0                                                                # needed for Phi(0) in Phi(t_e) + [0, Hbar eps]
    hbar = up(Hb*(Hb*Hb + 2*k*Hb - 1))
    assert De + hbar*eps/(1 - kap) < B, 'Lemma K: H box'
    Hbar = up(Hb); Qbar = up(1 + 2*k*Hb + Hb*Hb); phb = Hbar
    lam0 = (-rho/T)*((-Qbar*eps).exp().union(arb(1)))
    rb = arb(0).union(-eps)
    P = k + q*rb*Hb; g = P*P/(1 - q*rb) + q*Hb*Hb*rb; w1 = 1 - q*rb
    gam = (2*k*q*Hb + q*q*rb*Hb*Hb + k*k*q)/w1 + q*Hb*Hb
    cr = k*k*(2 + k*k + s); cm = 2*(1 + k*k)**2
    e1 = -(s + k*k)/q; e2 = -s/q
    assert e1 > 0 and e2 < 1 and kap > 0
    a1 = up(2*q*g - gam); b1 = up(w1*g*(2 + g) + s*g) + 2*up(w1*(1 + g)**2)
    gt = up(g*(2*q*rb - 1))
    a2 = phb*gt + a1/k
    b2 = up(g*w1)*(1 + eps*phb) + phb*eps*(up(w1*g*(2 + g)) + 2*up(w1*(1 + g)**2) + up(s*g)) + b1/k
    ig = up(1/(1 + g))
    cm1 = (Hbar*Hbar*eps + Hbar*Hbar/2)*ig; cm2 = Hbar*ig; cmp_ = Hbar*(Hbar*eps + 1)*ig + Hbar*Hbar*(up(g)*ig/2 + 1)
    m11 = arb.max(a1, a2/(1 - kap)); m12 = arb.max(b1*up(1/(1 - e1)), b2*up(1/(1 - e2)))
    Cu = arb.max(1 + 1/k, cm1 + cm2*(1 + 1/k))*up(1/e1)
    br = up(gam*(2 + s) + gam*(g + k*k) - q*g*(2 + g)); bm = up(2*gam*(2 + g + k*k) - 2*q*(1 + g)**2)
    i1s = up(1/(1 + s)); iqs = up(1/(q + s))
    crm = up(cr) + cm*(cm1 + cm2*(1 + 1/k))
    G1 = a1 + q*crm*i1s
    G2 = br + bm + q*Qbar*(up(cr) + cm)*i1s + q*cm*cmp_*i1s
    G3 = up(q*g - gam) + phb*(up(g*w1) + up(w1*g*(2 + g)) + up(s*g) + 2*up(w1*(1 + g)**2))
    Kbar = k*k + (up(cr) + cm)/k
    G4 = phb*gt + a1/k + q*(k*k*(1 + 1/k) + crm/k)*iqs
    G5 = G3 + (br + bm)/k + q*Qbar*Kbar*iqs + q*cm*cmp_*iqs/k
    d1 = 1 - eps*cmp_; d2 = 1 - (eps/q)*m11 - (eps/q)*m12*Cu/d1
    assert d1 > 0 and d2 > 0, 'Lemma K: bootstrap'
    out = dict(eps=S(eps), H_box=S(Hb), lambda0=S(lam0), G=[S(x) for x in (G1, G2, G3, G4, G5)], m11=S(m11), m12=S(m12), Cu=S(Cu), d2=S(d2))
    if sig_hull is not None: return out
    S1v, S2v = (e1*l).exp(), (e2*l).exp()                                        # interval values of t_e^{e1}, t_e^{e2}
    A1, A2, S12 = Eexp((1 - p['e1'])*l), Eexp((1 - p['e2'])*l), Eexp(-p['kap']*l)
    Pt = -(arb(0).union(Hbar*eps))                                               # Phi(t_e) - Phi(0), with Phi(t_e) := 0
    crE = p['k2']*(2 + p['k2'] + p['sig']); cmE = 2*(1 + p['k2'])*(1 + p['k2'])
    i1E = 1/(1 + p['sig']); iqE = 1/(p['q'] + p['sig'])
    amps = []
    for c in range(NCOL):
        r, p1, ps, p2, m = U[2 + 5*c:7 + 5*c]
        ri, p1i, psi, p2i, mi = Uiv[2 + 5*c:7 + 5*c]
        r_i = p1i*S1v; omi = p2i*S2v + Pt*r_i
        pe = arb.max(up(r_i), up(omi)); ue = arb.max(arb.max(up(ri), up(psi + Pt*ri)), up(mi))
        Ph = up((pe + (eps/q)*m12*ue/d1)/d2); Uh = up((ue + Cu*Ph)/d1)
        er1 = up((eps/q)*(G1*Ph + eps*G2*Uh/(2 - e1))/S1v); er2 = up((eps/q)*(G4*Ph/(1 - kap) + eps*G5*Uh/(2 - e2))/S2v)
        Jv = crE*r - cmE*m; Kv = -(p['k2']*(ps + Pt*r)) - Jv*p['ik']
        al1 = p1 - U[0]*A1*Jv*i1E                                                 # E1 t_e^{-e1}
        al2 = p2 + p1*S12*Pt - U[0]*A2*Kv*iqE                                     # E2 t_e^{-e2}
        amps.append((al1, al2, er1, er2))
        out[f'col{c}'] = dict(alpha1=[S(x) for x in al1.c], alpha2=[S(x) for x in al2.c], err1=S(er1), err2=S(er2), P_hat=S(Ph), U_sup=S(Uh))
    (a0, b0, ea0, eb0), (a1_, b1_, ea1, eb1) = amps
    Dm = (a0*b1_ - a1_*b0).iv_fine()
    u = lambda e: up(e.iv())
    derr = up(ea0*(u(b1_) + eb1) + u(a0)*eb1 + ea1*(u(b0) + eb0) + u(a1_)*eb0)
    D = Dm + arb(0, derr); sc = u(a0)*u(b1_) + u(a1_)*u(b0)
    out.update(D_mid_rad=[float(D.mid()), float(D.rad())], D=S(D), D_normalized=S(D/sc), amp_error=S(derr), sign=(1 if D > 0 else -1 if D < 0 else 0))
    return out

def run(mids, ws, taus, d=6, lend=-20.0, tag2=''):
    mid = fmpq(*map(int, mids.split('/'))); w = fmpq(*map(int, ws.split('/'))) if '/' in ws else fmpq(int(ws)); tau = fmpq(*map(int, taus.split('/')))
    os.makedirs('certs_iv', exist_ok=True)
    tag = f"k2_{mids.replace('/', '_')}_w_{ws.replace('/', '_')}_tau_{taus.replace('/', '_')}_d{d}{tag2}"
    fn = f'certs_iv/{tag}.json'; ck = f'certs_iv/{tag}.ckpt'
    if os.path.exists(fn): print('done', fn); return json.load(open(fn))
    t0 = time.time()
    p, U, cinfo = start(mid, w, tau, d)
    ts = time.time() - t0
    hs, ns = fmpq(0), 0
    if os.path.exists(ck):
        dd = json.load(open(ck)); U = [E([arb(x) for x in u]) for u in dd['U']]; hs = fmpq(*dd['l']); ns = dd['steps']
    wb = arb(0, arb(w).abs_upper()) if w > 0 else arb(0)
    k2iv = arb(mid) + wb
    piv = params(k2iv, tau, k2iv.sqrt())
    aiv = [None] + [a.iv() if isinstance(a, E) else a for a in EXPS(p)[1:]]
    pw = [arb_series([arb(1)/math.factorial(n) for n in range(N_TAY + 1)])]     # exp(a s) as E of series, exact mod s^{N+1}
    for a in EXPS(p)[1:]:
        an = [E([arb(1)]).pad()]
        for n in range(1, N_TAY + 1): an.append((an[-1]*a*(arb(1)/n)).pad())
        pw.append(E([arb_series([x.c[j] for x in an]) for j in range(E.D + 1)]))
    cur_l = lambda: (1 - arb(X0)).log() + arb(hs)
    while float(cur_l().mid()) > lend:
        U, h = step(p, piv, aiv, pw, U, cur_l()); hs += fmpq(*h.as_integer_ratio()); ns += 1
        if ns % 25 == 0:
            json.dump(dict(U=[[x.str(PREC//3) for x in u.c] for u in U], l=[int(hs.p), int(hs.q)], steps=ns), open(ck + '.tmp', 'w')); os.replace(ck + '.tmp', ck)
            rr = max(float(u.c[0].rad()) for u in U); ww = max(float(u.iv().rad()) for u in U)
            print(ns, f'l={float(cur_l().mid()):.3f} rad0={rr:.1e} width={ww:.1e} {time.time()-t0:.0f}s', flush=True)
    out = cone(p, piv, U, cur_l())
    lo, hi = fmpq(3, 2), fmpq(13, 5)                                              # sigma-hull for continuity in sigma (IV_NOTES 5)
    hull = (lo*k2iv - 1).union(hi*k2iv - 1)
    try: uni = cone(p, piv, U, cur_l(), hull); uni_ok = True
    except AssertionError as e: uni = dict(failed=str(e)); uni_ok = False
    res = dict(k2_mid=mids, w=ws, tau=taus, degree=d, prec_bits=PREC, taylor_order=N_TAY, theta=THETA, steps=ns, log_t_e=S(cur_l()),
               center=cinfo, cone=out, uniform_sigma_hull=dict(tau_lo='3/2', tau_hi='13/5', ok=uni_ok, **uni),
               seconds_start=round(ts), seconds=round(time.time() - t0))
    json.dump(res, open(fn, 'w'), indent=1)
    if os.path.exists(ck): os.remove(ck)
    print(fn, 'sign', out['sign'], 'D_normalized', out['D_normalized'], f'steps {ns} {time.time()-t0:.0f}s', flush=True)
    return res

def test():
    """Float check: fcone equals fields.bulk under the change of variables."""
    import random
    random.seed(1); k2 = 0.1; tau = 1.7; l = -1.3
    p = params(k2, tau, math.sqrt(k2)); ex = [math.exp(a*l) for a in (1, p['e1'], p['e2'], 1 - p['e1'], 1 - p['e2'], 1 - p['kap'])]
    T, S1, S2 = ex[:3]; k = p['k']
    def tocone(B):
        U = [B[0]/T, B[1]]
        for c in range(NCOL):
            r, r_, W, W_, m = B[3 + 5*c:8 + 5*c]
            U += [r, r_/S1, W - B[2]*r, (W_ - B[2]*r_ - r_/k)/S2, m]
        return U
    B = [-0.2, 2.5, 0.3] + [random.uniform(-1, 1) for _ in range(10)]
    FB = bulk(k, p['q'], p['sig'], B, NCOL); h = 1e-6
    U0 = tocone(B); exh = [math.exp(a*(l + h)) for a in (1, p['e1'], p['e2'], 1 - p['e1'], 1 - p['e2'], 1 - p['kap'])]
    T, S1, S2 = exh[:3]; U1 = tocone([b + h*f for b, f in zip(B, FB)])
    num = [(a - b)/h for a, b in zip(U1, U0)]; F = fcone(p, U0, ex)
    err = max(abs(a - b) for a, b in zip(num, F)); print('max |fcone - d/dl of transformed bulk flow| =', err); assert err < 1e-4
    E.setup(3, fmpq(1, 100))                                                      # E arithmetic self-check: (1+eps)/(1+eps) and exp
    a = E([arb(1), arb(1)]); o = (a*a.inv()).iv(); assert o.contains(1) and o.rad() < 1e-6
    e = Eexp(E([arb(0), arb(1)])).iv(); assert e.contains(arb('0.005').exp()) and e.overlaps(arb(1))
    print('ok')

if __name__ == '__main__':
    if sys.argv[1] == 'test': test()
    else: run(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 6, float(sys.argv[5]) if len(sys.argv) > 5 else -20.0)
