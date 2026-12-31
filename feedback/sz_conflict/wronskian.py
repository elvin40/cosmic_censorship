"""SZ function W(sigma,-1) = det[r_out, Psi_out](z=-1) in the SZ normalization.
Outgoing data at z=0: (a0,A0) = (1, k q/sigma) and (0, 1+sigma/q); first-order coefficients from SZ (5.44)-(5.45).
Start at t0 = -z = 1e-9 with r = a0+a1 t, Psi = A0+A1 t, then integrate the linear ODE to the center. No cone series of kss.py.
Only the background right side bg_rhs, the matrix linmat and the center series are taken from kss.py."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../k_selfsimilar'))
import numpy as np
from kss import bg_rhs, linmat, center_background
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

class BG:
    def __init__(s, k2, t0=1e-9, x1=0.2, Nc=50):
        s.k2, s.k, s.q, s.t0 = k2, np.sqrt(k2), 1 - k2, t0
        R, F = center_background(s.k, Nc); n = np.arange(Nc + 1); p = x1 ** n
        y0 = [R @ p, (x1 - 1) * ((R[1:] * n[1:]) @ p[:-1]), (x1 - 1) * (F @ p), 0]
        f = lambda l, y: [*bg_rhs(s.k, y[0], y[1], y[2]), y[2]]
        Y = solve_ivp(f, [np.log(1 - x1), np.log(t0)], y0, method='DOP853', rtol=1e-12, atol=1e-24).y[:, -1]
        s.b = np.array([1, Y[1] / Y[0], Y[2], Y[2]]); s.lam = -s.b[1] / t0        # R(0)=1, Phi(0)=0
    def out(s, sig, x=1e-3):
        """two outgoing solutions (r, th r, Psi, th Psi, m) at distance x from the center; shape (S,5,2)"""
        sg = np.atleast_1d(np.asarray(sig, complex)); k, K, q, t0, L = s.k, s.k2, s.q, s.t0, s.lam
        a0 = np.stack([1 + 0 * sg, 0 * sg], 1); A0 = np.stack([k * q / sg, 1 + sg / q], 1); g = sg[:, None]
        a1 = -L * (K * (g + 2 + K) * a0 + 2 * k * (1 + K) * A0) / (g - K)
        A1 = np.stack([L * k ** 3 * (sg + K + 2) / ((sg - K) * sg), K * L * (sg + K + 2) / (q * (sg - K))], 1)   # pole at -q removed by hand
        m0 = (-K * a0 * (2 + K + g) / 2 - k * (1 + g) * A0) / ((1 + K) * (g - K))
        y = np.stack([a0 + a1 * t0, a1 * t0, A0 + A1 * t0, A1 * t0, m0], 1)
        def f(l, Y):
            b = Y[:4].real; yy = Y[4:].reshape(y.shape); M0, M1 = linmat(k, *b)
            return np.concatenate([[*bg_rhs(k, *b[:3]), b[2]], (M0 @ yy + g[:, :, None] * (M1 @ yy)).ravel()])
        Y = solve_ivp(f, [np.log(t0), np.log(1 - x)], np.concatenate([s.b.astype(complex), y.ravel()]), method='DOP853', rtol=1e-10, atol=1e-22).y[:, -1]
        return Y[4:].reshape(y.shape)
    def W(s, sig, x=1e-3):
        y = s.out(sig, x); return y[:, 0, 0] * y[:, 2, 1] - y[:, 0, 1] * y[:, 2, 0]

if __name__ == '__main__':
    for k2 in (0.001, 0.01, 0.02, 0.05):
        for t0 in (1e-9, 1e-7):
            b = BG(k2, t0); q, k = b.q, b.k; f = lambda s, x=1e-3: b.W(s, x)[0].real
            s0 = brentq(f, -1, -q + 3 * k2, xtol=1e-11)
            print(f'k2={k2} t0={t0}: lam0={b.lam:.6f}  W(-1)={f(-1):.6f} (x=1e-2: {f(-1,1e-2):.6f}, x=1e-4: {f(-1,1e-4):.6f})  W(-q)={f(-q):.6f}'
                  f'  zero {s0:.8f}  (zero+1)/k2={(s0+1)/k2:.5f}', flush=True)
        eta = .1; n = 60; a = np.arange(n) / n; c = np.array([-1 - eta - 1j, -eta - 1j, -eta + 1j, -1 - eta + 1j, -1 - eta - 1j])
        p = np.concatenate([c[i] + (c[i + 1] - c[i]) * a for i in range(4)]); w = BG(k2, 1e-9).W(p); m = 1 + p / q; d = np.angle(np.roll(w, -1) / w)
        print('   SZ box: number of zeros %.6f (max phase step %.2f); on the boundary max|W-(1+s/q)| = %.4f = %.3f k; max ratio to |1+s/q| = %.3f'
              % (d.sum() / 2 / np.pi, abs(d).max(), abs(w - m).max(), abs(w - m).max() / k, (abs(w - m) / abs(m)).max()))
        b = BG(k2); y = b.out(-1., x=.9)[0].real / (1 - 1 / q); R = np.exp(solve_ivp(lambda l, y: [bg_rhs(k, *y[1:4])[0] / y[1], *bg_rhs(k, *y[1:4])], [np.log(1e-9), np.log(.1)], [0, *b.b[:3]], rtol=1e-11, atol=1e-22).y[0, -1])
        print('   sigma=-1, z=-0.1: Psi_out/(1-1/q) = (%.5f, %.5f), translation (0, r) = (0, %.5f), 2 k lam0 |z| = %.5f' % (y[0, 1], y[2, 1], R, 2 * k * b.lam * .1), flush=True)
