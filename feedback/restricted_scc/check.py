"""Checks for RESTRICTED_SCC.md, Sections 3.1 and 3.3 (floating point, no error bounds; stdlib only)."""
from math import log, sqrt, exp

# Part 1: wave action. Mode equation on -dt^2 + sum t^{2p_i} dx_i^2, x = ln t, sig = sum p_i:
#   f'' + (sig-1) f' + t^2 w^2 f = 0,  w^2 = sum k_i^2 t^{-2p_i}.  Claim: amp^2 * w * t^sig is constant.
def w(t, p, k): return sqrt(sum(a*a*t**(-2*b) for a, b in zip(k, p)))

def action_ratio(p, k, t0):
    sig = sum(p)
    def rhs(x, f, g): return g, -(sig-1)*g - exp(2*x)*w(exp(x), p, k)**2*f
    def act(x, f, g):
        t = exp(x); W = w(t, p, k)
        return (f*f + (g/(t*W))**2)/2*W*t**sig
    x = log(t0); f, g = 1.0, 0.0; a0 = act(x, f, g)
    while x < 0:
        h = min(0.02/(exp(x)*w(exp(x), p, k)), 0.01, -x)
        a = rhs(x, f, g); b = rhs(x+h/2, f+h/2*a[0], g+h/2*a[1])
        c = rhs(x+h/2, f+h/2*b[0], g+h/2*b[1]); d = rhs(x+h, f+h*c[0], g+h*c[1])
        f += h/6*(a[0]+2*b[0]+2*c[0]+d[0]); g += h/6*(a[1]+2*b[1]+2*c[1]+d[1]); x += h
        if h == 0: break
    return act(0.0, f, g)/a0

t0, eta = 1e-2, 0.03
for name, p in [("Kasner", (-1/3, 2/3, 2/3)), ("FLRW p=1/3", (1/3,)*3), ("Milne-type p=1", (1., 1., 1.))]:
    for i in (0, 1):
        k = [0., 0., 0.]; k[i] = t0**p[i]/(eta*t0)      # physical frequency 1/(eta t0) at t0
        r = action_ratio(p, k, t0)
        print(f"{name:15s} axis {i}: action(1)/action(t0) = {r:.3f}")
        assert abs(r-1) < 0.08

# Part 2: exponent of t0 in ||.||^2_{H^s} at t=1 for eps = eta t0: 2-(2s-1)(1-p); zero at s = 1/2+1/(1-p).
for p, s in [(-1/3, 1.25), (0, 1.5), (1/3, 2.0), (2/3, 3.5)]:
    assert abs(0.5+1/(1-p)-s) < 1e-12 and abs(2-(2*s-1)*(1-p)) < 1e-12
    print(f"p = {p:+.3f}: border order {s}")

# Part 3: inserted ball, difference (e/r)^a on e<r<1 with scaled derivatives, 1/2<a<1:
# H^m norm^2 = int (e/r)^{2a} r^{2-2m} dr; slopes 2a, 1, -1 for m = 0, 1, 2.
def I(e, m, a, n=20000):
    L = log(1/e); return sum(exp(-2*a*u)*(e*exp(u))**(3-2*m) for u in (L*(j+.5)/n for j in range(n)))*L/n
a = 0.9
for m, want in [(0, 1.8), (1, 1.0), (2, -1.0)]:
    sl = log(I(1e-6, m, a)/I(1e-8, m, a))/log(100)
    print(f"H^{m}: slope of norm^2 {sl:.3f}, expected {want}"); assert abs(sl-want) < 0.02
print("all checks pass")
