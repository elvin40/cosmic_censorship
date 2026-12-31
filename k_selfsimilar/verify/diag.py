# Diagnostics of the mode: constraint, endpoints, gauge invariant, small k.
import sys, numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from modes import BG, D, dirichlet, incoming, second, center_start, f
from checks import exact

def invariant(bg, y, v):
    """I = d(mu) - (mu'/X') dX, X = phi + k log r. Zero on every pure gauge solution; T gives a nonzero value."""
    z, b, mu = bg.at(y); R, R1, R2, P, P1, P2, M, M1 = b; k = bg.k
    a0, b0, c0 = v[0], v[3], v[6]
    dmu = 2*c0/R - 2*M*a0/R**2; dX = (b0 - P*a0)/R + k*a0/R
    mu1 = 2*M1/R - 2*M*R1/R**2; X1 = P1 + k*R1/R
    return dmu - mu1/X1*dX, abs(dmu) + abs(mu1/X1*dX)

for k2 in [float(a) for a in sys.argv[1:]]:
    bg = BG(k2); k, q = bg.k, bg.q
    root = brentq(lambda x: D(bg, x)[0], -1 + 1.2*k2, -1 + 2.8*k2, xtol=1e-14)
    det, Fm, S = D(bg, root)
    c = np.linalg.svd(Fm)[2][-1]                                     # null vector: mode = c1 D1 + c2 D2
    y0, S0 = center_start(bg, root, 1e-3)
    sol = solve_ivp(f(bg, root), [y0, -bg.Y + 1e-9], (S0 @ c)[:, None].ravel(), method='DOP853', rtol=1e-12, atol=1e-15, dense_output=True)
    print(f'k2={k2}: sigma*={root:.10f} omega/k2={(root+1)/k2:.5f} ingoing exponents r:{-(root+k2)/q:.4f} Psi:{-root/q:.4f}')
    st0 = S0 @ c
    a2, b2, n, _, z = second(bg, root, y0, st0); x = 1 + z
    print(f'  center x={x:.0e}: rho/x={st0[0]/x:.5f} w/x={st0[2]/x:.5f} rho_zz={a2:.4f} w_zz={b2:.4f} n/x^3={n/x**3:.5f} n/x^2={n/x**2:.2e}')
    for y in (-5., -15., -25., -35.):
        st = sol.sol(y); a2, b2, n, L, z = second(bg, root, y, st)
        Fi = incoming(bg, root, st, y)
        print(f'  cone y={y:5.0f}: rho={st[0]:+.6f} rho_z={st[1]:+.6f} w={st[2]:+.6f} w_z={st[3]:+.6f} z*rho_zz={z*a2:+.2e} z*w_zz={z*b2:+.2e} ingoing amplitudes={Fi[0]:+.1e},{Fi[1]:+.1e} (generic size {np.abs(Fm).max():.1e})')
    worst = 0; inv = []
    for y in np.linspace(-0.02, -30, 60):
        h = 1e-4; st = sol.sol(y); a2, b2, n, L, z = second(bg, root, y, st)
        npl = second(bg, root, y + h, sol.sol(y + h))[2]; nmi = second(bg, root, y - h, sol.sol(y - h))[2]
        n1 = (npl - nmi)/(2*h)/z
        v = np.array([st[0], st[1], a2, st[2], st[3], b2, n, n1])
        worst = max(worst, np.max(np.abs(L @ v)/(np.abs(L) @ np.abs(v))))
        inv.append(invariant(bg, y, v))
    inv = np.array(inv)
    g = np.array([invariant(bg, y, np.array(exact(bg, y, 'G', root)))for y in (-0.5, -3.0)])
    t = np.array([invariant(bg, y, np.array(exact(bg, y, 'T', -1.0)))for y in (-0.5, -3.0)])
    print(f'  max rel residual of all four equations (2.18)-(2.21) linearized, incl. v-mass eq: {worst:.1e}')
    print(f'  gauge invariant I: mode max|I|/scale={np.max(np.abs(inv[:,0])/inv[:,1]):.3f}; exact gauge solution: {np.max(np.abs(g[:,0])/g[:,1]):.1e}; translation T: {np.max(np.abs(t[:,0])/t[:,1]):.3f}')
    Tst = lambda y: (lambda b: np.array([0, 0, b[0], b[1]]))(bg.at(y)[1])
    Sst = lambda y: (lambda b: np.array([b[0], b[1], b[0]*b[3], b[1]*b[3] + b[0]*b[4]]))(bg.at(y)[1])
    print(f'  sigma=-1: r_in amplitude of T under the continued outgoing family = {incoming(bg, -1.0, Tst(-30.), -30.)[0]:.6f}; 2 k lam0 = {2*k*bg.lam0:.6f}; of S = {incoming(bg, -1.0, Sst(-30.), -30.)[0]:.6f}; lam0(1+k2) = {bg.lam0*(1+k2):.6f}')
