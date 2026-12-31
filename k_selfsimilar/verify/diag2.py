import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from modes import BG, D, second, center_start, f
k2 = 0.1; bg = BG(k2)
root = brentq(lambda x: D(bg, x)[0], -1 + 1.2*k2, -1 + 2.8*k2, xtol=1e-14)
c = np.linalg.svd(D(bg, root)[1])[2][-1]
y0, S0 = center_start(bg, root, 1e-3)
sol = solve_ivp(f(bg, root), [y0, -39], (S0 @ c), method='DOP853', rtol=1e-12, atol=1e-15, dense_output=True)
def res(sol, sg, y, h):
    st = sol.sol(y); a2, b2, n, L, z = second(bg, sg, y, st)
    nn = [second(bg, sg, y + j*h, sol.sol(y + j*h))[2] for j in (-2, -1, 1, 2)]
    n1 = (nn[0] - 8*nn[1] + 8*nn[2] - nn[3])/(12*h)/z
    v = np.array([st[0], st[1], a2, st[2], st[3], b2, n, n1])
    return np.abs(L @ v)/(np.abs(L) @ np.abs(v)), n, n1
for y in (-0.01, -0.05, -0.3, -1, -3, -10, -25):
    for h in (1e-3, 1e-4):
        r, n, n1 = res(sol, root, y, h)
        print('mode y=%6.2f h=%.0e' % (y, h), r, 'n=%.3e n_z=%.3e' % (n, n1))
# same test on a generic Dirichlet solution at a non-mode sigma
sg = -0.6; y0, S0 = center_start(bg, sg, 1e-3)
s2 = solve_ivp(f(bg, sg), [y0, -39], S0[:, 0], method='DOP853', rtol=1e-12, atol=1e-15, dense_output=True)
for y in (-0.05, -1, -10):
    print('generic Dirichlet sigma=-0.6 y=%6.2f' % y, res(s2, sg, y, 1e-4)[0])
