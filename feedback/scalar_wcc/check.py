"""Two checks for SCALAR_WCC.md.  Run: ../.venv/bin/python check.py
1. border order e = kappa/(1-kappa) and size of the smallest trapping bump in C^j.
2. finite-dimensional test of Theorem 1: d-parameter families against a stable set of codimension N."""
import numpy as np

print("1. data bump that has relative size 1 and relative width 1 at r_C = e^{-t}:")
print("   width h = e^{-(1-k)t}, amplitude e^{-kt} = h^e, C^j size h^{e-j}")
for n, k in [("self-similar 1/3", 1/3), ("echoing 1", .386), ("echoing 2", .661),
             ("echoing 3", .768), ("echoing 4", .825), ("echoing 5", .859)]:
    e = k/(1-k)
    print(f"   {n:17s} kappa={k:.3f} e={e:.3f}  C^j sizes -> 0 for j = 0..{int(np.ceil(e))-1}"
          f"   exponents j=0..4: " + " ".join(f"{e-j:+.2f}" for j in range(5)))

# x' = 2x + nonlinear (x in R^N expanding), y' = y/2 + ... (contracting); stable set of 0 is a graph x = psi(y)
def leave(x, y, N, n=60, r=1.0):
    """first step at which |x| > r (n if never)"""
    out = np.full(x.shape[0], n); alive = np.ones(x.shape[0], bool)
    for i in range(n):
        x, y = 2*x + .3*np.sin(y) + .1*x**2, .5*y + .1*np.sum(x, 1, keepdims=True)*y
        gone = alive & (np.abs(x).max(1) > r)
        out[gone] = i; alive &= ~gone
        x = np.where(alive[:, None], x, 0); y = np.where(alive[:, None], y, 0)
    return out

print("2. longest stay near the fixed point over a one-parameter family")
rng = np.random.default_rng(0)
p = np.linspace(-1, 1, 2_000_001)[:, None]
best = {}
for N in (1, 2, 3):
    s = []
    for _ in range(6):
        a, b = rng.normal(size=(1, N)), rng.normal(size=(1, 1))
        c = rng.normal(size=(1, N))*.1 * (N > 1)
        s.append(int(leave(p*a + c, .5 + b*p, N).max()))
    best[N] = s
    print(f"   N={N}: longest stays {s}")
# a family can miss a set of codimension 1 altogether (one of the six does), so the test for N=1 counts families
assert sum(v >= 18 for v in best[1]) >= 4 and max(best[2]) <= 15 and max(best[3]) <= 15
print("   N=1: most families come as close as the grid of 2e6 parameters allows; N>=2: none does. OK")
