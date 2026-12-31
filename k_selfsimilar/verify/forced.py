# Does in-class data with r_p^0 = 0 excite the mode? Laplace transform of the linearized PDE:
# (L0 + sigma L1) uhat = L1 u0. Data: r_p^0 = 0, Psi_p^0 = smooth bump supported in (-0.8,-0.2), m_p^0 from the v-mass equation.
# Solve with Dirichlet + no-ingoing conditions; the coefficient of the homogeneous solutions has a pole at sigma* iff the mode is excited.
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from derive import lin_f
from modes import BG, D, center_start

def bump(z):
    xi = (z + 0.5)/0.3
    if abs(xi) >= 1: return 0., 0., 0.
    u = 1 - xi*xi; B = np.exp(-1/u); d1 = -2*xi/u**2; d2 = -2/u**2 - 8*xi*xi/u**3
    return B, B*d1/0.3, B*(d1*d1 + d2)/0.09

def run(bg, sig, ncol):
    k, q = bg.k, bg.q
    def rhs(y, U):
        z, b, _ = bg.at(y)
        L = np.array(lin_f(z, sig, k, *b), float); L1 = np.array(lin_f(z, sig + 1, k, *b), float) - L
        w0 = bump(z); n0 = U[-1]
        n0z = -(L[3, 3:6] @ w0 + L[3, 6]*n0)/L[3, 7]                      # v-mass equation for the data
        src = L1 @ np.array([0, 0, 0, *w0, n0, n0z])
        A = L[2] - q*z*L[3]; S = U[:-1].reshape(4, ncol); dS = np.empty_like(S)
        for j in range(ncol):
            f = src if j == ncol - 1 else 0*src
            v = np.array([S[0, j], S[1, j], 0, S[2, j], S[3, j], 0, 0, 0])
            v[6] = (f[2] - q*z*f[3] - A @ v)/A[6]
            a2, b2 = np.linalg.solve(L[:2][:, [2, 5]], f[:2] - L[:2] @ v)
            dS[:, j] = z*np.array([S[1, j], a2, S[3, j], b2])
        return np.concatenate([dS.ravel(), [z*n0z]])
    y0, S0 = center_start(bg, sig, 1e-3)
    U0 = np.concatenate([np.column_stack([S0, np.zeros(4)]).ravel(), [0.]])
    ye = -30.
    sol = solve_ivp(rhs, [y0, ye], U0, method='DOP853', rtol=1e-11, atol=1e-14, max_step=0.02)
    # ingoing amplitudes from z*rho_zz and z*w_zz (exact residuals, valid with forcing)
    d = rhs(ye, sol.y[:, -1])[:-1].reshape(4, ncol); z = -np.exp(ye)
    F = np.array([d[1]/z*np.exp((1 + (sig + k*k)/q)*ye)*(-q*z)/(1 + sig), d[3]/z*np.exp((1 + sig/q)*ye)*(-q*z)])
    c = -np.linalg.solve(F[:, :2], F[:, 2])
    return c, np.linalg.det(F[:, :2]), F[:, 2], sol.y[-1, -1]

for k2 in [float(a) for a in sys.argv[1:]]:
    bg = BG(k2)
    root = brentq(lambda x: D(bg, x)[0], -1 + 1.2*k2, -1 + 2.8*k2, xtol=1e-14)
    print(f'k2={k2} sigma*={root:.9f}')
    for d in (0.1, 1e-2, 1e-3, 1e-4, -1e-4, -1e-3):
        c, det, Fp, n0 = run(bg, root + d, 3)
        print(f'  sigma=sigma*{d:+.0e}: coefficients of the two Dirichlet solutions {c}, |c|*|d|={np.linalg.norm(c)*abs(d):.5f}, m_p^0 at cone={n0:.3e}')
