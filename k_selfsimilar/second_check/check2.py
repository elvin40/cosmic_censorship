"""Second check of REFEREE.md 5.3 (lemma L4): exact double series in (xi, eta) = (lambda0 t, c2 t^kappa) at the cone.
Exact arithmetic in Q (k^2 = 1/100) or Q(sqrt(1/10)) (k^2 = 1/10). Uses the certified vector field fields.bulk (read only).
Run: .venv/bin/python check2.py   (about a minute)"""
import sys
from flint import fmpq
sys.path.insert(0, '<repo>/k_selfsimilar/proof')
from fields import bulk

class QK:                                   # x + y k, k^2 = K2 (not a square)
    K2 = fmpq(1, 10)
    def __init__(s, x=0, y=0): s.x, s.y = fmpq(x), fmpq(y)
    @staticmethod
    def c(o): return o if isinstance(o, QK) else QK(o) if isinstance(o, (int, fmpq)) else None
    def __add__(s, o):
        o = QK.c(o); return NotImplemented if o is None else QK(s.x + o.x, s.y + o.y)
    __radd__ = __add__
    def __neg__(s): return QK(-s.x, -s.y)
    def __sub__(s, o):
        o = QK.c(o); return NotImplemented if o is None else QK(s.x - o.x, s.y - o.y)
    def __rsub__(s, o): return -(s - o)
    def __mul__(s, o):
        o = QK.c(o); return NotImplemented if o is None else QK(s.x*o.x + s.y*o.y*QK.K2, s.x*o.y + s.y*o.x)
    __rmul__ = __mul__
    def inv(s): n = s.x*s.x - s.y*s.y*QK.K2; return QK(s.x/n, -s.y/n)
    def __truediv__(s, o):
        o = QK.c(o); return NotImplemented if o is None else s*o.inv()
    def __rtruediv__(s, o): return QK.c(o)*s.inv()
    def __eq__(s, o): o = QK.c(o); return s.x == o.x and s.y == o.y
    def __float__(s): return float(s.x.p)/float(s.x.q) + float(s.y.p)/float(s.y.q)*(float(QK.K2.p)/float(QK.K2.q))**0.5
    def __repr__(s): return f'({s.x} + {s.y} k)'

class Ser:                                  # truncated series sum c[a][b] xi^a eta^b, a <= A, b <= B
    A = 2; B = 12; F = fmpq
    def __init__(s, c=None): s.c = c if c is not None else [[Ser.F(0)]*(Ser.B + 1) for _ in range(Ser.A + 1)]
    @staticmethod
    def const(x): r = Ser(); r.c[0][0] = Ser.F(0) + x; return r
    @staticmethod
    def conv(o): return o if isinstance(o, Ser) else Ser.const(o)
    def __add__(s, o): o = Ser.conv(o); return Ser([[x + y for x, y in zip(p, r)] for p, r in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s): return Ser([[-x for x in p] for p in s.c])
    def __sub__(s, o): return s + (-Ser.conv(o))
    def __rsub__(s, o): return Ser.conv(o) + (-s)
    def __mul__(s, o):
        if not isinstance(o, Ser): return Ser([[x*o for x in p] for p in s.c])
        r = Ser()
        for a1 in range(Ser.A + 1):
            nz1 = [(b, x) for b, x in enumerate(s.c[a1]) if not x == 0]
            if not nz1: continue
            for a2 in range(Ser.A + 1 - a1):
                nz2 = [(b, x) for b, x in enumerate(o.c[a2]) if not x == 0]
                row = r.c[a1 + a2]
                for b1, x in nz1:
                    for b2, y in nz2:
                        if b1 + b2 > Ser.B: break
                        row[b1 + b2] = row[b1 + b2] + x*y
        return r
    __rmul__ = __mul__
    def inv(s):
        i0 = 1/s.c[0][0]; r = Ser()
        for a in range(Ser.A + 1):
            for b in range(Ser.B + 1):
                acc = Ser.F(0) + (1 if a == b == 0 else 0)
                for a1 in range(a + 1):
                    for b1 in range(b + 1):
                        if (a1, b1) != (a, b) and not r.c[a1][b1] == 0 and not s.c[a - a1][b - b1] == 0:
                            acc = acc - r.c[a1][b1]*s.c[a - a1][b - b1]
                r.c[a][b] = acc*i0
        return r
    def __truediv__(s, o): return s*o.inv() if isinstance(o, Ser) else s*(1/(Ser.F(0) + o))
    def __rtruediv__(s, o): return s.inv()*o
    def iszero(s): return all(x == 0 for p in s.c for x in p)

def solve(Mx, bv):                          # Gauss elimination over the field
    n = len(Mx); M = [row[:] + [bv[i]] for i, row in enumerate(Mx)]
    for i in range(n):
        p = next(j for j in range(i, n) if not M[j][i] == 0); M[i], M[p] = M[p], M[i]
        iv = 1/M[i][i]; M[i] = [x*iv for x in M[i]]
        for j in range(n):
            if j != i and not M[j][i] == 0: f = M[j][i]; M[j] = [x - f*y for x, y in zip(M[j], M[i])]
    return [M[i][n] for i in range(n)]

def run(K2, sig, A, B):
    n = (K2.q - K2.p)//K2.p                                              # kappa = k^2/(1-k^2) = 1/n
    if K2 == fmpq(1, 100): F = fmpq; k = fmpq(1, 10)
    else: F = QK; QK.K2 = K2; k = QK(0, 1)
    Ser.A, Ser.B, Ser.F = A, B, F
    q = 1 - k*k; kap = k*k/q; assert kap == fmpq(1, n)
    print(f'--- k^2 = {K2}, kappa = 1/{n}, sigma = {sig}, truncation a <= {A}, b <= {B}')
    # background: rho = sum_{a>=1} rho_ab xi^a eta^b, h = H - 1/k, Phi (Phi = 0 at the cone)
    rho, h, Phi = Ser(), Ser(), Ser(); rho.c[1][0] = F(0) - 1; h.c[0][1] = F(0) + 1
    obs = []
    for a in range(0, A + 1):
        H = h + 1/k
        Rr = -(rho*rho*(1 + 2*k*H + H*H))                               # (D - 1) rho = Rr
        for b in range(B + 1):
            div = a + b*kap - 1
            if div == 0: obs.append(('rho', a, b, Rr.c[a][b] == 0)); continue
            rho.c[a][b] = Rr.c[a][b]/div
        Rh = rho*H*(H*H + 2*k*H - 1)                                    # (D - kappa) h = Rh
        for b in range(B + 1):
            div = a + b*kap - kap
            if div == 0: obs.append(('h', a, b, Rh.c[a][b] == 0)); continue
            h.c[a][b] = Rh.c[a][b]/div
        RP = rho*(h + 1/k)
        for b in range(B + 1):
            if a + b > 0: Phi.c[a][b] = RP.c[a][b]/(a + b*kap)
    H = h + 1/k
    print('  zero divisors (unknown, a, b, right side == 0):', obs)
    assert all(o[3] for o in obs), 'resonant obstruction is not zero'
    assert all(x == 0 for x in rho.c[0]) and all(x == 0 for x in rho.c[1][1:]) and all(x == 0 for x in h.c[0][2:])
    D = lambda f, lam=0: Ser([[x*(a + b*kap - lam) for b, x in enumerate(p)] for a, p in enumerate(f.c)])
    F3 = bulk(k, q, sig, [rho, H, Phi], 0)
    assert (D(rho) - F3[0]).iszero() and (D(h) - F3[1]).iszero() and (D(Phi) - F3[2]).iszero(), 'background series is not a solution'
    print('  background: formal solution of fields.bulk to this order; rho_0b = 0, rho_1b = 0 (b >= 1), h_0b = 0 (b >= 2); no log term')
    print('  Phi row t^1: nonzero b =', [b for b, x in enumerate(Phi.c[1]) if not x == 0])
    # mode matrix A(xi, eta): column j = bulk on the unit vector e_j
    Am = [[None]*5 for _ in range(5)]
    for j in range(5):
        y = [0]*5; y[j] = 1
        col = bulk(k, q, sig, [rho, H, Phi] + y, 1)[3:]
        for i in range(5): Am[i][j] = Ser.conv(col[i])
    e1 = -(sig + k*k)/q; e2 = -sig/q
    A0 = [[Am[i][j].c[0][0] for j in range(5)] for i in range(5)]
    nm = ['r', 'th r', 'W', 'th W', 'm']
    # claim: A(0, eta) kills the columns r, W, m; A(0, eta) - A0 lives in the m row only
    assert all(x == 0 for j in (0, 2, 4) for i in range(5) for x in Am[i][j].c[0]), 'A(0, eta) does not kill e_r, e_W, e_m'
    off = sorted({(nm[i], nm[j]) for i in range(5) for j in range(5) for b in range(1, B + 1) if not Am[i][j].c[0][b] == 0})
    print('  A(0, eta) kills columns r, W, m for all b <=', B, '; A(0, eta) - A0 nonzero entries (row, col):', off)
    assert A0[1][1] == e1 and A0[3][3] == e2
    print(f'  A0 eigenvalues 0, 0, 0, e1 = {float(e1):.6f}, e2 = {float(e2):.6f}; e1/kappa = {float(e1/kap):.4f}, e2/kappa = {float(e2/kap):.4f}')
    # outgoing family Y = Y0 + Z, Y0 = [e_r e_W e_m], Z rows a >= 1: (a + b kappa - A0) Z_ab = [A (Y0 + Z)]_ab - A0 Z_ab
    Y = [[Ser() for _ in range(3)] for _ in range(5)]
    for c, j in enumerate((0, 2, 4)): Y[j][c].c[0][0] = F(0) + 1
    mindiv = None
    for a in range(1, A + 1):
        for c, _pass in ((c, p) for c in range(3) for p in range(2)):       # pass 2: the m row of A(0, eta) couples Z_ab to Z_ab', b' < b
            AY = [sum((Am[i][j]*Y[j][c] for j in range(5)), Ser()) for i in range(5)]
            for b in range(B + 1):
                lam = a + b*kap
                rhs = [AY[i].c[a][b] - sum((A0[i][j]*Y[j][c].c[a][b] for j in range(5)), F(0)) for i in range(5)]
                Mx = [[(lam if i == j else 0) - A0[i][j] for j in range(5)] for i in range(5)]
                for d in (lam, lam - e1, lam - e2):
                    assert not d == 0
                    mindiv = float(d) if mindiv is None else min(mindiv, float(d))
                zc = solve(Mx, rhs)
                for i in range(5): Y[i][c].c[a][b] = zc[i]
    for c in range(3):
        for i in range(5):
            res = D(Y[i][c]) - sum((Am[i][j]*Y[j][c] for j in range(5)), Ser())
            assert res.iszero(), 'outgoing series is not a solution'
    print(f'  outgoing family: 3 formal solutions to this order, smallest divisor {mindiv:.6f} > 0 (no resonance, no log term)')
    for i in (0, 2, 4):
        nzb = sorted({b for c in range(3) for b in range(1, B + 1) if not Y[i][c].c[1][b] == 0})
        nz2 = sorted({b for c in range(3) for b in range(1, B + 1) if not Y[i][c].c[2][b] == 0})[:6] if A >= 2 else []
        print(f'  component {nm[i]:4s}: t^1 row, nonzero powers b >= 1 of S: {nzb[:8]}; t^2 row, first nonzero b >= 1: {nz2}')
    assert all(Y[i][c].c[1][b] == 0 for i in (0, 1, 2, 3) for c in range(3) for b in range(1, B + 1)), 't^1 row of r, W is not constant'
    # first-order outgoing relations (Lemma K, E1 = E2 = 0 at order t): th r = rho J/(1+sigma), th W - th r/k = rho K/(q+sigma)
    cr = k*k*(2 + k*k + sig); cm = 2*(1 + k*k)*(1 + k*k)
    for c in range(3):
        r0, W0, m0 = Y[0][c].c[0][0], Y[2][c].c[0][0], Y[4][c].c[0][0]
        J = cr*r0 - cm*m0; K = -k*k*W0 - J/k
        assert Y[1][c].c[1][0] == -J/(1 + sig) and Y[3][c].c[1][0] - Y[1][c].c[1][0]/k == -K/(q + sig)
    print('  t^1 coefficients of th r, th W equal the first-order outgoing relations of Lemma K (E1 = E2 = 0 at order t)')

run(fmpq(1, 10), fmpq(-79, 100), 3, 12)
run(fmpq(1, 10), fmpq(-789, 1000), 2, 12)
run(fmpq(1, 100), fmpq(-98, 100), 2, 102)
run(fmpq(1, 100), fmpq(-979, 1000), 2, 102)
