# float checks: bulk vs kss (bg_rhs, linmat); center vs bulk by the chain rule
import sys, numpy as np
sys.path.insert(0, '..'); import kss
from fields import bulk, center, to_bulk
rng = np.random.default_rng(0)
for _ in range(5):
    k = rng.uniform(.1, .5); q = 1 - k*k; sig = rng.uniform(-1.2, -.3)
    R, R1, Ph1, Ph = rng.uniform(.3, 1), -rng.uniform(.1, 1), rng.uniform(.1, 1), rng.uniform(-1, 1)
    rho, H = R1/R, R*Ph1/R1; y = rng.normal(size=5)
    F = bulk(k, q, sig, [rho, H, Ph, *y], 1)
    _, dR1, dPh1 = kss.bg_rhs(k, R, R1, Ph1)
    drho = dR1/R - rho**2; dH = R1*Ph1/R1 + R*dPh1/R1 - R*Ph1*dR1/R1**2
    A0, A1 = kss.linmat(k, R, R1, Ph1, Ph)
    e1 = max(abs(F[0] - drho), abs(F[1] - dH), abs(F[2] - Ph1), np.abs(np.array(F[3:]) - (A0 + sig*A1) @ y).max())
    x = rng.uniform(.05, .5); v = np.concatenate([[rng.uniform(.5, 1.5), rng.uniform(.1, .5), rng.uniform(-1, 1)], rng.normal(size=5)])
    h = 1e-6; Fc = np.array(center(k, q, sig, x, list(v), 1))
    dU = (np.array(to_bulk(x + h, list(v + h*Fc/x), 1)) - np.array(to_bulk(x - h, list(v - h*Fc/x), 1)))/(2*h)
    e2 = np.abs(-(1 - x)*dU - np.array(bulk(k, q, sig, to_bulk(x, list(v), 1), 1))).max()
    print(f'bulk vs kss {e1:.1e}   center vs bulk {e2:.1e}'); assert e1 < 1e-11 and e2 < 1e-6
