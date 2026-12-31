"""Full nonlinear evolution in (s,z): unknowns P=R_z, Q=W_z at Legendre nodes; N from its z-ODE, M from the v-constraint.
Data: background + eps * bump with bump = O(z^4) at the light cone and exactly zero r-perturbation.  Prints the deviation
of 2m/r at the light cone and its growth rate per unit s (expected: sigma*+1)."""
import sys
from matrix_check import *

def setup(bg, n):
    xi, wt = np.polynomial.legendre.leggauss(n); z = (xi - 1) / 2
    V = np.polynomial.legendre.legvander(xi, n); c = V[:, :n].T * wt * (2 * np.arange(n)[:, None] + 1) / 2
    I = np.array([(V[:, 1] + V[:, 0]) if j == 0 else (V[:, j + 1] - V[:, j - 1]) / (2 * j + 1) for j in range(n)]).T
    dV = np.array([np.polynomial.legendre.legval(xi, np.polynomial.legendre.legder(np.eye(n)[j])) for j in range(n)]).T
    end = lambda s: (np.array([s ** j for j in range(n)]) @ c)
    return z, I @ c / 2, 2 * dV @ c, end(-1.), end(1.)

def rhs(k, z, J, Dz, e0, P, Q, diag=False):
    q = 1 - k * k; R = J @ P; W = J @ Q; Sz = Q - W * P / R; f = Sz ** 2 / P
    M = np.linalg.solve(np.eye(len(z)) + J @ np.diag(f / R), J @ (f / 2)); g = 2 * M / (R - 2 * M)
    N = -q * (e0 @ P) * np.exp(J @ (g * P / R))
    zero = g * N * P / R
    if diag: return R, W, M, N
    return zero - q * P - q * z * (Dz @ P) + P, zero * W / R - k * P - q * Q - q * z * (Dz @ Q) + Q

if __name__ == '__main__':
    k2 = float(sys.argv[1]); smax = float(sys.argv[2]); n = int(sys.argv[3])
    bg = Background(k2); k = bg.k; z, J, Dz, e0, e1 = setup(bg, n)
    R, Rz, Pz, Ph = background_at(bg, -z); y0 = np.r_[Rz, Rz * Ph + R * Pz]
    f = lambda s, y: np.concatenate(rhs(k, z, J, Dz, e0, y[:n], y[n:]))
    res = f(0, y0)                                     # polynomials cannot resolve t^kap: subtract this constant residual,
    F = lambda s, y: f(s, y) - res                     # so that the exact background is an equilibrium (well-balanced form)
    print('background residual (subtracted)', np.abs(res).max())
    ts = np.arange(0, smax + .01, 1.)
    def run(eps):
        y = y0.copy(); y[n:] += eps * Dz @ ((1 + z) * z ** 4 * 30)
        sol = solve_ivp(F, [0, smax], y, method='LSODA', rtol=1e-10, atol=1e-13, t_eval=ts)
        mu = []
        for v in sol.y.T:
            R, W, M, N = rhs(k, z, J, Dz, e0, v[:n], v[n:], True); mu.append(e1 @ (2 * M / R))   # mass ratio at the light cone
        return np.array(mu), sol
    b, _ = run(0.)
    for eps in (1e-5, -1e-5, 1e-3, -1e-3):
        a, sol = run(eps); d = a - b[:len(a)]
        with np.errstate(all='ignore'): rate = np.log(np.abs(d[1:] / d[:-1]))
        print('k2', k2, 'eps', eps, 'reached s=', sol.t[-1], '\n  2m/r at cone - background', np.array2string(d[::2], precision=2), '\n  rate', np.round(rate[::2], 3), flush=True)
