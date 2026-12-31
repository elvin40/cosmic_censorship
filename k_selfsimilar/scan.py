"""usage: scan.py check | scan.py run k2 [k2 ...]   (appends to scan.csv, skips finished k2)"""
import os, sys, time
from kss import *
from matrix_check import operator

CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scan.csv')
HEAD = 'k2,cone_match_residual,c,sigma_star,omega_star,omega_star_over_k2,sigma_star_N11,sigma_star_matrix,sigma_1_matrix,sigma_2,D_at_minus1,zeros_in_box,max_phase_step,n_contour,u_constraint,nongauge_fraction,cpu_s\n'

def make(k2, **kw):
    return Background(k2, **{'tm': min(0.1, 0.8 * k2 + 0.004), **kw})

def zero(b, x0, x1):
    f0, f1 = D(b, np.array([x0, x1])).real
    for _ in range(15):
        if abs(x1 - x0) < 1e-12 or f1 == f0: break
        x0, f0, x1 = x1, f1, x1 - f1 * (x1 - x0) / (f1 - f0); f1 = D(b, x1)[0].real
    return x1

def gauge_vector(b, bb, sig):
    """Exact pure-gauge solution (u,v) -> reparametrization that keeps the axis at z=-1, for any sigma."""
    k, q, t = b.k, b.q, b.tm; R, R1, P1, Ph = bb; _, R2, P2 = bg_rhs(k, R, R1, P1)
    e = 1 - (sig + 1) / q; T = t ** (e - 1); P = k + q * P1
    r = q * R1 - R - q * T * R1; r1 = q * R2 - R1 - q * T * ((e - 1) * R1 + R2)
    return np.array([r, r1, R * (P - q * T * P1) + Ph * r,
                     R1 * (P - q * T * P1) + R * (q * P2 - q * T * ((e - 1) * P1 + P2)) + P1 * r + Ph * r1])

def mode_content(b, sig):
    _, c, bb, yc, yo = D(b, [sig], True); Y = np.concatenate([yc[0], yo[0]], 1); nr = np.linalg.norm(Y, axis=0)
    v = np.linalg.svd(Y / nr)[2][-1].conj() / nr; y = (Y[:, :2] @ v[:2])[:4]; G = gauge_vector(b, bb, sig)
    return c.max(), np.linalg.norm(y - np.vdot(G, y) / np.vdot(G, G) * G) / np.linalg.norm(y)

def count(b, left=-1 + 1e-6, right=5., top=30.):
    """Zeros of D in left<Re<right, |Im|<top by the argument principle (D is real on the real axis)."""
    path = lambda u: np.where(u < 1, right + 1j * top * u, np.where(u < 2, right + (left - right) * (u - 1) + 1j * top, left + 1j * top * (3 - u)))
    # the known factor tm^(-2 sigma/q) rotates fast along Im sigma; removing it does not change the zeros and prevents phase aliasing
    fd = lambda u: D(b, path(u)) * np.exp(2 * path(u) / b.q * np.log(b.tm))
    n = int(10 * top); u = np.unique(np.concatenate([np.linspace(0, 1, n), np.linspace(1, 2, int(10 * (right - left))), np.linspace(2, 3, n), 3 - np.geomspace(1 / n, 1e-4 / top, 20)])); f = fd(u)
    for _ in range(8):
        dp = np.angle(f[1:] / f[:-1]); bad = np.abs(dp) > 0.4
        if not bad.any(): break
        un = (u[1:] + u[:-1])[bad] / 2; fn = fd(un); o = np.argsort(np.r_[u, un]); u, f = np.r_[u, un][o], np.r_[f, fn][o]
    dp = np.angle(f[1:] / f[:-1])
    return dp.sum() / np.pi, np.abs(dp).max(), len(u)

def row(k2):
    c0 = time.process_time(); b = make(k2); g = 2 * k2
    s = zero(b, -1 + g * 1.02, -1 + g * 1.05); s11 = zero(make(k2, N=11), s, s + 1e-4)
    ev = np.sort(np.linalg.eigvals(operator(b, 64)[0]).real)[::-1]
    s2 = zero(b, ev[2] - 1e-3, ev[2] + 1e-3); z, ph, n = count(b); uc, ng = mode_content(b, s)
    return [k2, b.match_res, b.c, s, s + 1, (s + 1) / k2, s11, ev[0], ev[1], s2, D(b, -1 + 1e-9)[0].real, z, ph, n, uc, ng, time.process_time() - c0]

def check():
    b = Background(1 / 3 - 1e-10); assert abs(b.c) < 1e-8 and abs(b.r1 + .5) < 1e-8                # smooth exact solution at k^2=1/3
    s = zero(b, -.34, -.33); assert abs(s + 1 / 3) < 1e-7 and mode_content(b, s)[1] < 1e-6; print('k2=1/3: only zero above -1 is pure gauge, sigma=', s)
    x0, x1 = .576, .577; B5 = lambda x: Background(x, tm=.05).c; f0, f1 = B5(x0), B5(x1)                                # second smooth solution, Brady et al. 2002
    for _ in range(4): x0, f0, x1 = x1, f1, x1 - f1 * (x1 - x0) / (f1 - f0); f1 = B5(x1)
    assert abs(x1 - .577) < 1e-3; print('second smooth solution (c=0) at k2=%.8f, c=%.1e (published: 0.577)' % (x1, f1))
    b = Background(x1, tm=.05); print('  lambda at that k2: %.6f' % (zero(b, .06, .07) + 1))
    b = Background(.577, tm=.05); s = zero(b, .06, .07); print('  lambda at k2=0.577: %.6f (published 1.0654 +- 0.0005)' % (s + 1)); assert abs(s + 1 - 1.0654) < 5e-4
    s = zero(b, -.58, -.57); print('  its other zero in (-1,0):', s, 'nongauge fraction', mode_content(b, s)[1])
    ev = np.sort(np.linalg.eigvals(operator(b, 48)[0]).real)[::-1]; print('  matrix:', ev[:4])
    b = make(.1); sg = np.array([-.4 + .3j, .8 + 2j]); _, _, bb, yc, _ = D(b, sg, True)
    for i in range(2):
        G = gauge_vector(b, bb, sg[i]); x = np.linalg.lstsq(yc[i][:4], G, rcond=None)[0]; assert np.linalg.norm(yc[i][:4] @ x - G) < 1e-10 * np.linalg.norm(G)
    ev = np.linalg.eigvals(operator(b, 64)[0]); assert np.abs(ev + 1).min() < 1e-5; print('k2=0.1: gauge identity holds; translation mode at', ev[np.abs(ev + 1).argmin()])
    print('all checks passed')

if __name__ == '__main__':
    if sys.argv[1] == 'check': check(); sys.exit()
    if not os.path.exists(CSV): open(CSV, 'w').write(HEAD)
    for a in sys.argv[2:]:
        if any(l.split(',')[0] == a for l in open(CSV)): continue
        r = row(float(a)); open(CSV, 'a').write(a + ',' + ','.join('%.12g' % x for x in r[1:]) + '\n'); print(a, r[3], r[11], '%.1f s' % r[-1], flush=True)
