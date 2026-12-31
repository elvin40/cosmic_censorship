# Independent mode solver for the k-self-similar interior. Uses derive.py (own linearization of (2.18)-(2.21)).
# y = ln(-z). Center y=0, cone y -> -inf. State (rho, rho_z, w, w_z); n algebraic from (2.20) - q z (2.21).
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from derive import lin_f

class BG:
    """Background in y = ln(-z); state (R, R_z, P, P_z) so that no component decays toward the cone."""
    def __init__(s, k2, Y=40.0, x0=1e-4):
        s.k2, s.k, s.q, s.Y = k2, np.sqrt(k2), 1 - k2, Y
        k, q = s.k, s.q
        a2 = -k2/(2*q); p0 = k/(2*q); p1 = k*(2*q - k2)/(6*q*q)          # center series, R'(-1)=1
        y0 = [x0 + a2*x0**2, 1 + 2*a2*x0, p0*x0 + p1*x0**2/2, p0 + p1*x0]
        s.sol = solve_ivp(s.rhs, [np.log(1 - x0), -Y], y0, method='DOP853', rtol=1e-13, atol=1e-15, dense_output=True)
        e = s.sol.y[:, -1]
        s.Rscale, s.Pshift = 1/e[0], -e[2]
        s.lam0 = e[1]/e[0]                                                 # r'(0)/r(0)
        s.p_cone = e[3]                                                    # phi'(z) at the last point
    def aux(s, z, R, R1, P1):
        k, q = s.k, s.q; nu = q*z*R1 - R
        g = R*(q*z*P1**2/R1 - (k + q*z*P1)**2/nu)
        return g, nu
    def rhs(s, y, Yv):
        k, q = s.k, s.q; R, R1, P, P1 = Yv; z = -np.exp(y)
        g, nu = s.aux(z, R, R1, P1)
        return [z*R1, (k*k + g*nu/R)*R1/q, z*P1, -(q*R*P1 + nu*P1 + R1*(k + q*z*P1))/(q*R)]
    def at(s, y):
        """z, and (R0,R1,R2,P0,P1,P2,M0,M1) in z-derivatives, normalized R(0)=1, P(0)=0."""
        R, R1, P, P1 = s.sol.sol(y); z = -np.exp(y)
        _, zR2, _, zP2 = s.rhs(y, [R, R1, P, P1])
        g, _ = s.aux(z, R, R1, P1); mu = g/(1 + g)
        c = s.Rscale; R, R1, zR2 = c*R, c*R1, c*zR2; P = P + s.Pshift
        return z, (R, R1, zR2/z, P, P1, zP2/z, mu*R/2, R**2/(2*R1)*P1**2*(1 - mu)), mu

def second(bg, sig, y, st):
    """(rho_zz, w_zz, n) from the state."""
    z, b, _ = bg.at(y); q = bg.q
    L = np.array(lin_f(z, sig, bg.k, *b), dtype=float)            # rows E1..E4; cols a0 a1 a2 b0 b1 b2 c0 c1
    A = L[2] - q*z*L[3]
    assert abs(A[7]) < 1e-9*abs(A[6]) + 1e-13, 'n_z does not cancel'
    v = np.array([st[0], st[1], 0, st[2], st[3], 0, 0, 0])
    n = -(A @ v)/A[6]
    v[6] = n
    a2, b2 = np.linalg.solve(L[:2][:, [2, 5]], -(L[:2] @ v))
    return a2, b2, n, L, z

def f(bg, sig):
    def rhs(y, S):
        S = S.reshape(4, -1); out = np.empty_like(S)
        for j in range(S.shape[1]):
            a2, b2, _, _, z = second(bg, sig, y, S[:, j])
            out[:, j] = z*np.array([S[1, j], a2, S[3, j], b2])
        return out.ravel()
    return rhs

def center_start(bg, sig, xs):
    """Two regular Dirichlet solutions at x = xs with self-consistent second-order Taylor terms."""
    y = np.log(1 - xs); cols = []
    for r1, w1 in ((1.0, 0.0), (0.0, 1.0)):
        st = lambda r2, w2: np.array([r1*xs + r2*xs**2, r1 + 2*r2*xs, w1*xs + w2*xs**2, w1 + 2*w2*xs])
        F = lambda u: np.array(second(bg, sig, y, st(*u))[:2]) - 2*np.array(u)
        F0 = F((0, 0)); J = np.column_stack([F((1, 0)) - F0, F((0, 1)) - F0])
        cols.append(st(*np.linalg.solve(J, -F0)))
    return y, np.column_stack(cols)

def dirichlet(bg, sig, xs=1e-3, yend=None, dense=False):
    y0, S0 = center_start(bg, sig, xs)
    yend = -bg.Y + 1e-9 if yend is None else yend
    return solve_ivp(f(bg, sig), [y0, yend], S0.ravel(), method='DOP853', rtol=1e-11, atol=1e-14, dense_output=dense)

def incoming(bg, sig, st, y):
    """Scaled ingoing amplitudes of a state at y: (r_in, Psi_in). Both tend to constants as y -> -inf."""
    k, q, k2, l0 = bg.k, bg.q, bg.k2, bg.lam0
    E1 = st[1] - (k2*l0*(sig + 2 + k2)*st[0] + 2*k*l0*(1 + k2)*st[2])/(sig - k2)   # = [(1+sig) rho_z + d1 rho + d2 w]/(1+sig)
    E2 = (q + sig)*st[3] + k*st[1] + k2*l0*st[2]
    return E1*np.exp((1 + (sig + k2)/q)*y), E2*np.exp((1 + sig/q)*y)

def D(bg, sig, yend=None):
    yend = -bg.Y + 1e-9 if yend is None else yend
    S = dirichlet(bg, sig, yend=yend).y[:, -1].reshape(4, 2)
    Fm = np.array([incoming(bg, sig, S[:, j], yend) for j in range(2)]).T
    return np.linalg.det(Fm), Fm, S

if __name__ == '__main__':
    for k2 in [float(a) for a in sys.argv[1:]] or [0.01, 0.05, 0.1]:
        bg = BG(k2)
        grid = np.linspace(-1.3, -0.12, 119)
        d = np.array([D(bg, sg)[0] for sg in grid])
        roots = [brentq(lambda x: D(bg, x)[0], grid[i], grid[i+1], xtol=1e-12) for i in range(len(grid)-1) if d[i]*d[i+1] < 0]
        dm1 = D(bg, -1.0)[0]
        print(f'k2={k2} lam0={bg.lam0:.9f} k*phi_z(end)/lam0={bg.k*bg.p_cone/bg.lam0:.6f} roots={roots} '
              f'(root+1)/k2={[(r + 1)/k2 for r in roots]} D(-1)/max|D|={dm1/np.abs(d).max():.4e}', flush=True)
