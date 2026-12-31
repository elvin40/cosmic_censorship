"""Rigorous enclosure of the ingoing-amplitude determinant Dhat(sigma) for the k-self-similar mode problem.
Usage: cert.py K2 SIGMA [SIGMA_LO SIGMA_HI | exact] [PREC=.. P_ORD=.. L_END=.. N_TAY=..]   (rationals, e.g. 1/100 -197/200).
Writes certs/k2_<K2>_sig_<SIGMA>.json. The KEY=VALUE options override the defaults (used for small k).
Every number below is an Arb ball; see THEOREM.md Appendix A for the lemmas (C = center, P = Picard step, K = cone)."""
import sys, os, json, time, hashlib
from functools import reduce
from flint import arb, acb, arb_series, arb_mat, fmpq, ctx
from fields import bulk, center, to_bulk, g_of

PREC, P_ORD, X0, X1, N_TAY, THETA, L_END = 512, 70, fmpq(1, 32), fmpq(1, 4), 64, 0.125, -28.0
NCOL, DIM, CR, RHO_FL, CY, Y_FL, Y_FB = 2, 13, 0.2, 0.002, 0.3, 0.3, 0.1
for _a in [a for a in sys.argv if '=' in a]:                                    # per-run overrides; defaults unchanged
    _k, _v = _a.split('='); assert _k in ('PREC', 'P_ORD', 'N_TAY', 'L_END'); globals()[_k] = float(_v) if _k == 'L_END' else int(_v); sys.argv.remove(_a)
ctx.prec = PREC
SHA = {f: hashlib.sha256(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f), 'rb').read()).hexdigest() for f in ('cert.py', 'fields.py')}
up = lambda a: abs(a).abs_upper() if isinstance(a, acb) else a.abs_upper()      # rigorous upper bound of |a|, as arb
sq = lambda rad: acb(arb(0, rad), arb(0, rad))                                   # square containing the disc |x| <= rad
S = lambda a: a.str(40)
amax = lambda xs: reduce(arb.max, xs)

class Dual:                                                                      # forward-mode derivative over acb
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

def center_start(k, q, sig):
    """Lemma C: enclosure of the center-regular solution at x = X0. Returns (v balls at X0, info)."""
    v0 = [arb(1), k/(2*q), arb(0), arb(1), arb(-1), arb(0), arb(0), arb(0), arb(0), arb(0), arb(1), arb(-1), arb(0)]
    co = [[a] for a in v0]                                                       # Taylor coefficients, exact recursion in balls
    # F(0, v0) = 0 (order 0 of the recursion). Proof: exact symbolic identity, constraint_cert.py check 5.
    # Here only a TEST: the balls contain 0 and are at rounding size (k is an inexact ball, so they are not exactly 0).
    f0 = center(k, q, sig, arb(0), v0, NCOL)
    assert all(a.contains(0) and a.rad() < arb(2)**(40 - PREC) for a in f0), 'F(0, v0) != 0'
    def F(n):                                                                    # coefficient n of center(x, sum co x^j)
        ctx.cap = n + 1
        return [f[n] for f in center(k, q, sig, arb_series([0, 1]), [arb_series(c) for c in co], NCOL)]
    f1 = F(1)
    J = [[None]*DIM for _ in range(DIM)]
    for j in range(DIM):
        co[j].append(arb(1)); fj = F(1); co[j].pop()
        for i in range(DIM): J[i][j] = fj[i] - f1[i]
    for n in range(1, P_ORD + 1):
        c = F(n)
        sol = arb_mat([[(n if i == j else 0) - J[i][j] for j in range(DIM)] for i in range(DIM)]).solve(arb_mat([[a] for a in c]))
        for i in range(DIM): co[i].append(sol[i, 0])
    # residual of the exact truncated series on |x| <= X1: zero of order P_ORD+1 at 0 (Schwarz lemma)
    x1 = sq(arb(X1)); vp = [horner(c, x1) for c in co]; dvp = [horner([j*c[j] for j in range(1, len(c))], x1) for c in co]
    Fv = center(k, q, sig, x1, vp, NCOL)
    M2 = amax([up(x1*d - f) for d, f in zip(dvp, Fv)])*(arb(X0)/arb(X1))**(P_ORD + 1)
    delta = up(M2)
    # Lipschitz constant of F in v on the tube |x| <= X0, |v_i - vp_i(x)| <= delta
    x0 = sq(arb(X0)); n = DIM
    vt = [Dual(horner(c, x0) + sq(delta), [acb(int(i == j)) for j in range(n)]) for i, c in enumerate(co)]
    Ft = center(k, q, sig, x0, vt, NCOL)
    Lip = amax([sum(up(d) for d in f.d) for f in Ft])
    assert Lip < P_ORD, 'Lemma C: contraction fails'
    err = up(delta/(P_ORD + 1 - Lip))
    v = [horner(c, arb(X0)) + arb(0, err) for c in co]
    return v, dict(order=P_ORD, x0=str(X0), x1=str(X1), residual_bound_M2=S(M2), lipschitz=S(Lip), start_error=S(err),
                   F0_test_max_radius=S(amax([a.rad() for a in f0])))

def radii(mid, x):
    """Heuristic polydisc radii (any positive choice is valid; it only affects the step size)."""
    rad = [max(CR*abs(mid[0]), RHO_FL), CR*abs(mid[1]), CR*(abs(mid[2]) + 0.1*x)]
    for c in range(NCOL):
        w = (x, 1, x, 1, x*x); nrm = max(abs(mid[3 + 5*c + i])/w[i] for i in range(5))
        rad += [CY*(abs(mid[3 + 5*c + i]) + (Y_FL, Y_FB)[i % 2]*w[i]*nrm) for i in range(5)]
    return rad

def step(k, q, sig, U, l):
    """Lemma P: one Taylor step in l = log t with a rigorous remainder. Returns (U_new, h, steps info)."""
    x = 1 - float(arb(l).exp()); mid = [float(a.mid()) for a in U]
    rad = radii(mid, x)
    rad = [arb(r) for r in rad]
    Fb = bulk(k, q, sig, [acb(a) + sq(r) for a, r in zip(U, rad)], NCOL)
    rc = min(float((r/up(f)).lower()) for r, f in zip(rad, Fb))*(1 - 1e-9)     # radius of analyticity (strict lower bound)
    h = -THETA*rc*0.999
    co = [[a] for a in U]
    for n in range(N_TAY):
        ctx.cap = n + 1
        f = bulk(k, q, sig, [arb_series(c) for c in co], NCOL)
        for i in range(DIM): co[i].append(f[i][n]/(n + 1))
    th = arb(abs(h))/arb(rc)
    tail = th**(N_TAY + 1)/(1 - th)
    return [horner(c, arb(h)) + arb(0, up(r*tail)) for c, r in zip(co, rad)], h

def cone(k, q, sig, U, l, sig_iv=None):
    """Lemma K: amplitudes (scaled by t_e^{e_i}) with rigorous error; sig_iv = interval of sigma for uniform constants."""
    s = sig if sig_iv is None else sig_iv
    rho, H, Phi = U[:3]; kap = k*k/q
    assert rho < 0
    eps = up(rho)
    De = up(H - 1/k); B = De*arb('1.001') + arb('1e-9'); Hb = arb(1/k) + arb(0, B)
    hbar = up(Hb*(Hb*Hb + 2*k*Hb - 1))
    assert De + hbar*eps/(1 - kap) < B, 'Lemma K: H box'
    assert Hb > 0, 'Lemma K (d): H > 0 on the box'
    # sign of lim (H - 1/k) t^-kap equals the sign of H(t_e) - 1/k when |H(t_e) - 1/k| > hbar eps/(1 - kap); negative means c > 0
    c_pos = bool(H - 1/k < -hbar*eps/(1 - kap))
    Hbar = up(Hb); Qbar = up(1 + 2*k*Hb + Hb*Hb); phb = Hbar
    lam0 = (-rho/arb(l).exp())*((-Qbar*eps).exp().union(arb(1)))
    rb = arb(0).union(-eps)                                                      # rho in [-eps, 0]
    g = g_of(k, q, rb, Hb); w1 = 1 - q*rb
    gam = (2*k*q*Hb + q*q*rb*Hb*Hb + k*k*q)/w1 + q*Hb*Hb                         # g - k^2 = rho*gam
    cr = k*k*(2 + k*k + s); cm = 2*(1 + k*k)**2
    e1 = -(s + k*k)/q; e2 = -s/q
    assert e1 > 0 and e2 < 1 and kap > 0                                         # e2 - e1 = kap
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
    d1 = 1 - eps*cmp_; d2 = 1 - (eps/q)*m11 - (eps/q)*m12*Cu/d1                  # bootstrap denominators (column-independent)
    assert d1 > 0 and d2 > 0, 'Lemma K: bootstrap'
    out = dict(eps=S(eps), H_box=S(Hb), lambda0=S(lam0), G=[S(x) for x in (G1, G2, G3, G4, G5)], m11=S(m11), m12=S(m12), Cu=S(Cu),
               cmp=S(cmp_), d1=S(d1), d2=S(d2), H_minus_inv_k=S(H - 1/k), c_positive_certified=c_pos)
    if sig_iv is not None: return out
    C = Phi + arb(0).union(Hbar*eps)                                             # Phi-hat at the cone
    amps = []
    for c in range(NCOL):
        r, r_, W, W_, m = U[3 + 5*c:8 + 5*c]
        W = W - C*r; W_ = W_ - C*r_; om = W_ - r_/k
        pe = arb.max(up(r_), up(om)); ue = arb.max(arb.max(up(r), up(W)), up(m))
        Ph = up((pe + (eps/q)*m12*ue/d1)/d2); Uh = up((ue + Cu*Ph)/d1)
        Jv = cr*r - cm*m; Kv = -k*k*W - Jv/k
        E1 = r_ - rho*Jv/(1 + sig); E2 = om - rho*Kv/(q + sig)
        er1 = up((eps/q)*(G1*Ph + eps*G2*Uh/(2 - e1))); er2 = up((eps/q)*(G4*Ph/(1 - kap) + eps*G5*Uh/(2 - e2)))
        amps.append((E1 + arb(0, er1), E2 + arb(0, er2)))
        out[f'col{c}'] = dict(E1=S(E1), E2=S(E2), err1=S(er1), err2=S(er2), P_hat=S(Ph), U_sup=S(Uh), state=[S(a) for a in (r, r_, W, W_, m)])
    D = amps[0][0]*amps[1][1] - amps[1][0]*amps[0][1]
    sc = up(amps[0][0])*up(amps[1][1]) + up(amps[1][0])*up(amps[0][1])
    out.update(Dhat=S(D), Dhat_normalized=S(D/sc), Dhat_normalized_mid_rad=[float((D/sc).mid()), float((D/sc).rad())], sign=(1 if D > 0 else -1 if D < 0 else 0))
    return out, lam0

def run(k2s, sgs, siv=None):
    k2 = fmpq(*map(int, k2s.split('/'))); sg = fmpq(*map(int, sgs.split('/')))
    os.makedirs('certs', exist_ok=True); tag = f"k2_{k2s.replace('/', '_')}_sig_{sgs.replace('/', '_')}"
    fn = f'certs/{tag}.json'; ck = f'certs/{tag}.ckpt'
    if os.path.exists(fn): print('done', fn); return
    k = arb(k2).sqrt(); q = 1 - arb(k2); sig = arb(sg); t0 = time.time()
    if os.path.exists(ck):
        d = json.load(open(ck)); U = [arb(a) for a in d['U']]; l = fmpq(*d['l']); ns = d['steps']; cinfo = d['center']
    else:
        v, cinfo = center_start(k, q, sig)
        U = to_bulk(arb(X0), v, NCOL); l = None; ns = 0
    lv = (1 - arb(X0)).log() if l is None else None                              # l = log(1 - X0) + (exact sum of steps)
    hs = fmpq(0) if l is None else l
    def cur_l(): return (1 - arb(X0)).log() + arb(hs)
    while float(cur_l().mid()) > L_END:
        U, h = step(k, q, sig, U, cur_l()); hs += fmpq(*h.as_integer_ratio()); ns += 1
        if ns % 50 == 0:
            json.dump(dict(U=[a.str(PREC//3) for a in U], l=[int(hs.p), int(hs.q)], steps=ns, center=cinfo), open(ck + '.tmp', 'w')); os.replace(ck + '.tmp', ck)
            print(ns, f'l={float(cur_l().mid()):.3f} relrad={max(float(a.rad())/(abs(float(a.mid()))+1e-300) for a in U):.1e} {time.time()-t0:.0f}s', flush=True)
    if siv == ['exact']:                                                         # sigma = -1: columns must equal S/a and T/a
        rho, H, Phi = U[:3]; a, b = U[3:8], U[8:13]; g = g_of(k, q, rho, H)
        chk = {'colb r': b[0], 'colb th r': b[1], 'colb m': b[4], 'colb thW - rho W': b[3] - rho*b[2], 'colb W - cola r': b[2] - a[0],
               'cola th r - rho r': a[1] - rho*a[0], 'cola W - Phi r': a[2] - Phi*a[0], 'cola thW - rho(Phi+H) r': a[3] - rho*(Phi + H)*a[0],
               'cola m - g/(2(1+g)) r': a[4] - g/(2*(1 + g))*a[0]}
        assert all(v.contains(0) for v in chk.values())
        json.dump(dict(k2=k2s, sigma=sgs, sha256=SHA, prec_bits=PREC, steps=ns, seconds=round(time.time() - t0), log_t_e=S(cur_l()), all_contain_zero=True, residual_balls={n: S(v) for n, v in chk.items()},
                       cola_r=S(a[0])), open(fn, 'w'), indent=1)
        os.remove(ck) if os.path.exists(ck) else None
        print(fn, {n: float(v.rad()) for n, v in chk.items()}); return
    out, lam0 = cone(k, q, sig, U, cur_l())
    res = dict(k2=k2s, sigma=sgs, sha256=SHA, prec_bits=PREC, taylor_order=N_TAY, theta=THETA, steps=ns, log_t_e=S(cur_l()), center=cinfo, cone=out,
               background_at_t_e=[S(a) for a in U[:3]], seconds=round(time.time() - t0))
    if siv: res['uniform_constants_sigma_interval'] = dict(interval=siv, **cone(k, q, sig, U, cur_l(), arb(fmpq(*map(int, siv[0].split('/')))).union(arb(fmpq(*map(int, siv[1].split('/')))))))
    json.dump(res, open(fn, 'w'), indent=1)
    if os.path.exists(ck): os.remove(ck)
    print(fn, 'sign', out['sign'], 'Dhat_normalized', out['Dhat_normalized'], 'lambda0', out['lambda0'], f'{time.time()-t0:.0f}s')

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2], sys.argv[3:5] or None)
