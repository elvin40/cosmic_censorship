"""Test B: g = -2 du dV + f(V)^2 (dth1^2 + dth2^2), f = 1+|V|^b, V = -exp(-k v), k = 1.
Christoffel symbols ~ |V|^(b-1) near V = 0: in L^s iff (1-b)s < 1 iff b > 1-1/s = omega."""
import sympy as sp, numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
v, u, a1, a2 = X = sp.symbols('v u a1 a2', real=True); b = sp.symbols('b', positive=True)
def D11(g):
    gi = g.inv()
    Ga = [[[sp.simplify(sum(gi[k, h] * (sp.diff(g[h, i], X[j]) + sp.diff(g[h, j], X[i]) - sp.diff(g[i, j], X[h])) for h in range(4)) / 2)
            for j in range(4)] for i in range(4)] for k in range(4)]
    R = lambda d, c, a, e: (sp.diff(Ga[d][e][c], X[a]) - sp.diff(Ga[d][a][c], X[e])
                            + sum(Ga[d][a][m] * Ga[m][e][c] - Ga[d][e][m] * Ga[m][a][c] for m in range(4)))
    return sp.simplify(sum(g[2, d] * R(d, 0, 0, 2) for d in range(4)))
f = 1 + sp.exp(-b * v); dV = sp.exp(-v)
D = D11(sp.Matrix([[0, -dV, 0, 0], [-dV, 0, 0, 0], [0, 0, f**2, 0], [0, 0, 0, f**2]]))
print('D(d1,d1) =', D, '; check against f*b(b-1)|V|^b:', sp.simplify(D - f * b * (b - 1) * sp.exp(-b * v)))
Dn = sp.lambdify((v, b), D)
def Gam(V, y, F1p, F):  # chart (V,u,1,2): matrix Gamma(y), y=(V',u',1',2')
    p = F1p / F; M = np.zeros((4, 4))
    for i in (2, 3): M[i, i] = p * y[0]; M[i, 0] = p * y[i]; M[1, i] = F * F1p * y[i]
    return M
def run(bb, T, l):  # loop (d_v, r d_1) at v=T; exact chart quantities
    r = np.exp(-T); F = lambda V: 1 + abs(V)**bb; Fp = lambda V: -bb * abs(V)**(bb - 1)
    P = np.eye(4); I = 0.; vv = T
    for e, sg in ((0, 1), (1, 1), (0, -1), (1, -1)):
        v0 = vv
        def rhs(s, p):
            w = v0 + (sg * l * s if e == 0 else 0); V = -np.exp(-w)
            y = np.array([sg * l * np.exp(-w), 0, 0, 0]) if e == 0 else np.array([0, 0, sg * l * r, 0])
            fr = Fp(V); G = Gam(V, y, fr, F(V))
            n = max(np.linalg.norm(Gam(V, q, fr, F(V)), 2) for q in np.eye(4))
            return np.append((-G @ p[:16].reshape(4, 4)).ravel(), n)
        sol = solve_ivp(rhs, (0, 1), np.append(P.ravel(), 0.), rtol=1e-12, atol=1e-16, method='DOP853').y[:, -1]
        P = sol[:16].reshape(4, 4); I = max(I, sol[16]); vv = v0 + (sg * l if e == 0 else 0)
    M = np.diag([1., 1, 1, 1])  # F1 = r^-1 d_v = d_V at v=T
    return np.abs(P - np.eye(4)).max(), I, r
print('\nB1. loop l=0.1: |H-Id|, I_e, |D|, and the ratio |H-Id|/(l r I_e) (Step 6 says: bounded)')
for bb in (.2, .5, .8):
    rows = [(*run(bb, T, .1), abs(Dn(T, bb)), T) for T in (4, 8, 12, 16)]
    for h, I, r, d, T in rows: print(f'b={bb} T={T:2d} |H-Id|={h:.3e} I_e={I:.3e} |D|={d:.3e} ratio={h/(.1*r*I):.4f}')
    s = lambda i: np.polyfit([-x[4] for x in rows], [np.log(x[i]) for x in rows], 1)[0]
    print(f'   fitted exponents in r: |H-Id| {s(0):.4f} (b={bb}), I_e {s(1):.4f} (b-1={bb-1:.1f}), |D| {s(3):.4f}')
    assert abs(s(0) - bb) < .05 and abs(s(1) - bb + 1) < .05
print('\nB2. |D| / r^(omega-delta-delta\'), delta=delta\'=0.01, at r = 1e-10, 1e-50, 1e-200; norm int_0^1 |V|^((b-1)s) dV')
mp.mp.dps = 30
for bb in (.2, .5, .8):
    for s in (1.05, 1.2, 1.5, 2., 4., 8.):
        om = 1 - 1 / s; e = 1 + (bb - 1) * s
        q = [mp.mpf(10)**(-m) for m in (10, 50, 200)]
        ra = [mp.nstr(bb * (1 - bb) * x**bb * (1 + x**bb) / x**(om - .02), 3) for x in q]
        print(f'b={bb} s={s:4} omega={om:.3f} norm^s={"%.3g" % (1/e) if e > 1e-12 else "inf":>6}  ratios {ra}')
        if e > 1e-12: assert bb > om - .02
