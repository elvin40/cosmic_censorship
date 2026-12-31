"""Goal B check (exact, sympy): with h = H/k, Phih = Phi/k, wh = W/k, mh = m/k^2 the field fields.bulk is a rational
function of K = k^2 (k does not occur alone) and has no pole at K = 0. Run: .venv/bin/python cert_iv_scaling.py  (needs sympy and python-flint)"""
import sympy as sp
from fields import bulk
k, K, sig, rho, h, Ph, r, r_, w, w_, m = sp.symbols('k K sigma rho h Phih r thr wh thwh mh')
q = 1 - k**2
F = bulk(k, q, sig, [rho, k*h, k*Ph, r, r_, k*w, k*w_, k**2*m], 1)
G = [F[0], F[1]/k, F[2]/k, F[3], F[4], F[5]/k, F[6]/k, F[7]/k**2]              # derivatives of the rescaled variables
for i, e in enumerate(G):
    e = sp.cancel(sp.together(e))
    assert sp.cancel(e - e.subs(k, -k)) == 0, i                                  # even in k
    eK = sp.cancel(e.subs(k, sp.sqrt(K)))
    assert not eK.has(sp.sqrt(K)), i
    num, den = sp.fraction(eK)
    assert den.subs(K, 0) != 0, i                                                # regular at K = 0
    print(i, 'at K=0:', sp.factor(eK.subs(K, 0)))
print('ok: rescaled field is rational in k^2 and regular at k^2 = 0')

# Exact check that cert_iv.fcone is fields.bulk in the adapted variables (rhoh, H, r, p1, psi, p2, m).
import cert_iv as C
T, S1, S2, rh, H, Phi, p1, ps, p2, mm = sp.symbols('T S1 S2 rhoh H Phi p1 psi p2 m')
p = C.params(k**2, sp.Symbol('tau'), k); e1, e2, kap, sg = p['e1'], p['e2'], p['kap'], p['sig']
ex = [T, S1, S2, T/S1, T/S2, T*S1/S2]
rho_ = rh*T; thr = p1*S1; W = ps + Phi*r; thW = p2*S2 + thr/k + Phi*thr
B = bulk(k, q, sg, [rho_, H, Phi, r, thr, W, thW, mm], 1)
want = [B[0]/T - rh, B[1], B[3], B[4]/S1 - e1*p1, B[5] - B[2]*r - Phi*B[3],
        (B[6] - B[2]*thr - Phi*B[4] - B[4]/k)/S2 - e2*p2, B[7]]
got = C.fcone(p, [rh, H, r, p1, ps, p2, mm], ex, 1)
assert all(sp.cancel(sp.together(a - b)) == 0 for a, b in zip(want, got))
print('ok: cert_iv.fcone = fields.bulk in adapted variables (exact)')
