"""Symbolic checks for REVIEW_LEAN_GOWDY.md: vacuum equations for both signs of lambda, exponents, mode map."""
import sympy as sp

def ricci(g, x):
    n = len(x); gi = g.inv()
    G = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(n))/2
           for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, c: sp.simplify(sum(sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c])
        + sum(G[a][a][d]*G[d][b][c] - G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n))))

t, th, X, Y = sp.symbols('t theta x y', positive=True)
P = sp.Function('P')(t, th); L = sp.Function('L')(t, th)
R = {}
for s in (1, -1):
    F = t**sp.Rational(-1, 2)*sp.exp(s*L/2)
    R[s] = ricci(sp.diag(-F, F, t*sp.exp(P), t*sp.exp(-P)), (t, th, X, Y))

def on_shell(M, sg):
    """impose P_tt + P_t/t - P_thth = 0, L_t = sg t(P_t^2+P_th^2), L_th = sg 2 t P_t P_th"""
    Lt, Lth = sg*t*(P.diff(t)**2 + P.diff(th)**2), sg*2*t*P.diff(t)*P.diff(th)
    Ptt = P.diff(th, 2) - P.diff(t)/t
    def f(e):
        e = e.subs({L.diff(t, 2): Lt.diff(t), L.diff(th, 2): Lth.diff(th), L.diff(t, th): Lt.diff(th)})
        e = e.subs({L.diff(t): Lt, L.diff(th): Lth}).doit()
        return sp.simplify(e.subs(P.diff(t, 2), Ptt).doit())
    return M.applyfunc(f)

for s in (1, -1):
    for sg in (1, -1):
        M = on_shell(R[s], sg)
        print(f"metric t^-1/2 e^({s:+d} L/2), L_t = {sg:+d} t(P_t^2+P_th^2): Ricci zero = {M == sp.zeros(4)}",
              "" if M == sp.zeros(4) else [M[i, j] for i, j in ((0, 0), (0, 1), (1, 1), (2, 2))])
        assert (M == sp.zeros(4)) == (s == sg)

# exact Kasner member: P = -v ln t ; Lean/(15): lam = -v^2 ln t, e^{-lam/2}
v = sp.symbols('v', real=True)
for name, e in (("e^{-lam/2}", (v**2-1)/2), ("e^{+lam/2}", (-v**2-1)/2)):
    M = ricci(sp.diag(-t**e, t**e, t**(1-v), t**(1+v)), (t, th, X, Y))
    print(name, "Kasner Ricci zero:", M == sp.zeros(4), sp.factor(M[0, 0]))
p0 = (v**2-1)/4
q = [sp.simplify(p/(1+p0)) for p in (p0, (1-v)/2, (1+v)/2)]
want = [(v**2-1)/(v**2+3), 2*(1-v)/(v**2+3), 2*(1+v)/(v**2+3)]
assert all(sp.simplify(a-b) == 0 for a, b in zip(q, want))
assert sp.simplify(sum(q)-1) == 0 and sp.simplify(sum(a**2 for a in q)-1) == 0
print("Kasner exponents", q, "sum = sum of squares = 1")
for j, p in enumerate(((1-v)/2, (1+v)/2)):
    print("1 - (p_j - p_0) =", sp.factor(1-(p-p0)))

# mode map (P,P_tau)|_{t=1} -> (v_n, phi_n) through J0, Y0
from sympy import besselj as J, bessely as K, pi, log, EulerGamma as g
for n in (1, 10, 100, 1000):
    # P = a J0(nt)+b Y0(nt); P_tau = -t P_t = n t (a J1 + b Y1); v = -2b/pi, phi = a + (2b/pi)(ln(n/2)+gamma)
    A = sp.Matrix([[J(0, n), K(0, n)], [n*J(1, n), n*K(1, n)]]).evalf(30)
    B = sp.Matrix([[0, -2/pi], [1, 2/pi*(log(sp.Rational(n, 2))+g)]]).evalf(30)
    M = B*A.inv()
    print(n, "norm", sp.N(M.norm(), 5), "inverse norm", sp.N(M.inv().norm(), 5), "det", sp.N(M.det(), 5))

# explicit inhomogeneous member with v = 1 at some angles: P = v0 tau + cos(theta)(a J0(t) + b Y0(t)), t = e^{-tau}
import mpmath as mp
a, b, v0 = mp.mpf(1)/3, mp.mpf(-1), mp.mpf(1)/2
V = lambda h: v0 - 2*b/mp.pi*mp.cos(h)
phi = lambda h: mp.cos(h)*(a + 2*b/mp.pi*(mp.log(mp.mpf(1)/2) + mp.euler))
f = lambda T: a*mp.besselj(0, mp.e**-T) + b*mp.bessely(0, mp.e**-T)
fT = lambda T: mp.e**-T*(a*mp.besselj(1, mp.e**-T) + b*mp.bessely(1, mp.e**-T))
H = [mp.mpf(k)/3 for k in range(19)]
print("explicit member: v in [", V(mp.pi), ",", V(0), "], so v = 1 occurs with v' != 0")
print("mean of P_theta P_tau:", mp.nstr(mp.quad(lambda h: -mp.sin(h)*f(1)*(mp.cos(h)*fT(1)+v0), [0, mp.pi, 2*mp.pi]), 3))
lam0 = lambda h: 2*mp.quad(lambda s: -mp.sin(s)*f(1)*(mp.cos(s)*fT(1)+v0), [0, h])
for T in (2, 5, 10, 15):
    e = T*mp.e**(-2*T)
    u = max(abs(v0*T+mp.cos(h)*f(T)-V(h)*T-phi(h)) for h in H)/e
    ut = max(abs(-mp.sin(h)*f(T)+mp.sin(h)*(-2*b/mp.pi*T + (a+2*b/mp.pi*(mp.log(mp.mpf(1)/2)+mp.euler)))) for h in H)/e
    w = max(abs(v0+mp.cos(h)*fT(T)-V(h)) for h in H)/e
    m = max(abs(lam0(h)+mp.quad(lambda s: (v0+mp.cos(h)*fT(s))**2+mp.e**(-2*s)*(mp.sin(h)*f(s))**2, [1, T])-V(h)**2*T) for h in H[::6])
    print("tau", T, "sup|u|,|u_theta|,|w| / (tau e^{-2tau}):", mp.nstr(u, 5), mp.nstr(ut, 5), mp.nstr(w, 5), " sup|lam - v^2 tau|:", mp.nstr(m, 6))
