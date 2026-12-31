"""Independent mode finder: collocation of the linearized (s,z) system in (r_z, W_z), no light-cone series for the
perturbation and no use of the u-constraint. Polynomials in z are C^infinity at z=0, so they select the outgoing class."""
import sys
from kss import *

def background_at(bg, t):
    """R, R_z, Phi_z, Phi at t (array)."""
    k, kap = bg.k, bg.kap; out = np.zeros((len(t), 4)); n = np.arange(bg.Nc + 1); B = bg.cone; E = B['E']
    o = np.argsort(-t); mid = [i for i in o if bg.tm < t[i] < 1 - bg.xm]
    if mid:
        f = lambda l, y: [*bg_rhs(k, y[0], y[1], y[2]), y[2]]
        Y = solve_ivp(f, [np.log(1 - bg.xm), np.log(bg.tm)], bg.y0, method='DOP853', rtol=1e-13, atol=1e-15, t_eval=np.log(t[mid])).y
    for i in range(len(t)):
        x = 1 - t[i]
        if x <= bg.xm:
            p = x ** n; out[i] = [bg.Rc @ p, (bg.Rc[1:] * n[1:]) @ p[:-1], bg.Fc @ p, bg.Phc + np.append(0, bg.Fc[:-1] / n[1:]) @ p]
        elif t[i] <= bg.tm:
            y = [ev2(a, t[i], kap) for a in (B['R'], E * B['R'], E * B['Ph'], B['Ph'])]; out[i] = [y[0], -y[1] / t[i], -y[2] / t[i], y[3]]
        else:
            y = Y[:, mid.index(i)]; out[i] = [y[0], -y[1] / t[i], -y[2] / t[i], y[3]]
    return out.T

def operator(bg, n):
    k, q = bg.k, bg.q
    xi, wt = np.polynomial.legendre.leggauss(n); z = (xi - 1) / 2; t = -z
    V = np.polynomial.legendre.legvander(xi, n); c = V[:, :n].T * wt * (2 * np.arange(n)[:, None] + 1) / 2   # nodal -> Legendre
    I = np.zeros((n, n))                                                                                     # integral from xi=-1
    for j in range(n):
        I[:, j] = (V[:, 1] + V[:, 0]) if j == 0 else (V[:, j + 1] - V[:, j - 1]) / (2 * j + 1)
    J = I @ c / 2
    dV = np.array([np.polynomial.legendre.legval(xi, np.polynomial.legendre.legder(np.eye(n)[j])) for j in range(n)]).T
    Dz = 2 * dV @ c
    R, Rz, Pz, Ph = background_at(bg, t); W = R * Ph; N = q * z * Rz - R; g = galg(k, R, z * Rz, z * Pz); mu = g / (1 + g); M = mu * R / 2
    d = np.diag; Id = np.eye(n); O = np.zeros((n, n)); a = R * Pz / Rz; Sz = R * Pz
    Pm = np.hstack([Id, O]); Qm = np.hstack([O, Id]); r = J @ Pm; w = J @ Qm                 # maps from (r_z, W_z)
    Sh = Qm - d(Rz / R) @ w - d(Ph) @ Pm + d(Ph * Rz / R) @ r
    m = np.linalg.solve(Id + J @ d(a * Sz / R), J @ (d((1 - mu) * a) @ Sh - d((1 - mu) * a * a / 2) @ Pm + d(a * Sz * M / R ** 2) @ r))
    om = 2 * N * Rz / (R * R * (1 - mu) ** 2); v = g * N * Rz / R ** 2
    b = g * Rz / R
    Xz = d(om) @ m - d(om * mu / 2 + v) @ r + d(b * q * z + g * N / R) @ Pm                  # X/z without the b * r_s term
    Ps = np.linalg.solve(Id - d(b) @ J, Xz - q * Pm - q * d(z) @ Dz @ Pm)
    Xf = Xz + d(b) @ J @ Ps
    Qs = -q * Qm - q * d(z) @ Dz @ Qm - k * Pm + d(Ph) @ Xf + d(v) @ (w - d(Ph) @ r)
    return np.vstack([Ps, Qs]), z

if __name__ == '__main__':
    kw = eval(sys.argv[2]) if len(sys.argv) > 2 else {}
    bg = Background(float(sys.argv[1]), **kw)
    for n in (16, 32, 64, 96):
        ev = np.linalg.eigvals(operator(bg, n)[0]); ev = ev[np.argsort(-ev.real)]
        print(sys.argv[1], n, np.round(ev[:7], 5), flush=True)
