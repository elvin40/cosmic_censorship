"""Independent evolution test in Bondi gauge (u = proper time at the center, area radius r). No use of kss.py and no mode ansatz.
Ric = 2 dphi dphi. With h = d(r phi)/dr: phi = (1/r) int h dr, g = exp(int (h-phi)^2 dr/r), gb = (1/r) int g dr, 2m/r = 1 - gb/g.
Along an ingoing ray: dr/du = -gb/2, dh/du = (g-gb)(h-phi)/(2r).
Perturbation: r is not perturbed on u = -1; dh is a smooth bump inside the cone (the setup of Zheng, Theorem 3.1, with c0 = 0).
The exact linearization of the scheme is computed with a complex step (imaginary part 1e-30).
Diagnostic: Im(2m/r) at the cone ray v = 0 against S = -log(r_cone/r_cone(0)). It does not depend on the gauge, since 2m/r is constant on the background cone."""
import sys, numpy as np
from scipy.integrate import solve_ivp

def background(k2, taus):
    """k-self-similar h(x) at x = r/(-u), phi = Phi(x) + k s; dx/dtau = gb/2 - x, tau -> infinity at the cone."""
    k = np.sqrt(k2)
    def f(t, y):                         # x, Phi, F = x Phi_x, g, gb ; (gb/2-x) h_x + (g-gb) F/(2x) = k, h = Phi+F
        x, P, F, g, b = y; X = b / 2 - x
        return [X, F / x * X, k - (g - b) * F / (2 * x) - F / x * X, g * F * F / x * X, (g - b) / x * X]
    x0 = 1e-5; y0 = [x0, k * x0, k * x0, 1 + k2 * x0 ** 2 / 2, 1 + k2 * x0 ** 2 / 6]
    s = solve_ivp(f, [0, taus[-1]], y0, method='DOP853', rtol=1e-12, atol=1e-15, max_step=.05, t_eval=taus).y
    return s[0], s[1] + s[2], s[3], s[4]

def fields(r, h):
    c = lambda y0, y: y0 + np.append(0, np.cumsum(np.diff(r) * (y[1:] + y[:-1]) / 2))
    h1 = (h[1] - h[0]) / (r[1] - r[0]); hc = h[0] - h1 * r[0]                    # linear fit at the center
    P = c(r[0] * (hc + h1 * r[0] / 2), h) / r
    w = (h - P) ** 2 / r; g = np.exp(c((h1 / 2) ** 2 * r[0] ** 2 / 2, w))
    b = c(r[0] * (1 + (g[0] - 1) / 3), g) / r
    return P, g, b

def run(k2, n, Smax=9., bump=(.45, .12), eps=1e-30, cfl=.5):
    d = 1 / n; taus = np.append(np.arange(0, Smax + 24, d), Smax + 32)                # uniform in log distance to the cone
    x, h, g, b = background(k2, taus); xc = x[-1]
    keep = x > .3 * d; x, h = x[keep], h[keep]
    r = x.astype(complex); h = h + 1j * eps * np.exp(-((x / xc - bump[0]) / bump[1]) ** 2)
    f = lambda r, h: (lambda P, g, b: (-b / 2, (g - b) * (h - P) / (2 * r)))(*fields(r, h))
    out = []; S = 0.
    while S < Smax:
        while r[0].real < .3 * (r[1] - r[0]).real: r, h = r[1:], h[1:]            # drop rays that reach the center
        P, g, b = fields(r, h); S = -np.log(r[-1].real / xc); out.append((S, 1 - (b[-1] / g[-1]).real, -(b[-1] / g[-1]).imag / eps))
        du = min(cfl * 2 * r[0].real, d * r[-1].real)
        k1 = f(r, h); k_2 = f(r + du / 2 * k1[0], h + du / 2 * k1[1]); r, h = r + du * k_2[0], h + du * k_2[1]     # midpoint rule
    return np.array(out)

if __name__ == '__main__':
    star = {0.02: 0.040718605, 0.05: 0.103729799, 0.1: 0.210372299}
    for k2 in (0.02, 0.05, 0.1):
        for n in (50, 100, 200):
            o = run(k2, n); S, mu, dm = o.T; e = [np.interp(q, S, dm) for q in range(0, 10)]
            rate = [np.log(abs(e[i + 2] / e[i])) / 2 for i in (3, 5, 7)] if n else 0
            print(f'k2={k2} n={n}: background 2m/r at cone {mu[0]:.8f}..{mu[-1]:.8f} (exact {k2/(1+k2):.6f}); d(2m/r) at S=0..9:', ' '.join('%.3e' % v for v in e[:9]),
                  '| rate on S=3-5, 5-7, 7-9: %.5f %.5f %.5f | shooting %.5f, 2k2=%.3f' % (*rate, star[k2], 2 * k2), flush=True)
