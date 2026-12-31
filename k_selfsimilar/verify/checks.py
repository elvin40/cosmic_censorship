# Exact-solution checks of the linearization: translation T, scaling S, gauge G_sigma; background residuals.
import numpy as np
from derive import lin_f, bg_f
from modes import BG

def exact(bg, y, kind, sig):
    z, b, mu = bg.at(y); k, q = bg.k, bg.q
    R, R1, R2, P, P1, P2, M, M1 = b
    h = 1e-5                                             # third derivatives by differences of at()
    bp, bm = bg.at(y + h)[1], bg.at(y - h)[1]; dz = -np.exp(y + h) + np.exp(y - h)
    R3, P3, M2 = (bp[2] - bm[2])/dz, (bp[5] - bm[5])/dz, (bp[7] - bm[7])/dz
    if kind == 'T':   # (0, r, 0), sigma=-1
        return [0, 0, 0, R, R1, R2, 0, 0]
    if kind == 'S':   # (r, r phi, m), sigma=-1
        return [R, R1, R2, R*P, R1*P + R*P1, R2*P + 2*R1*P1 + R*P2, M, M1]
    e = -(sig + k*k)/q; t = -z; te = t**e; te1 = -e*t**(e - 1); te2 = e*(e - 1)*t**(e - 2)   # d/dz of (-z)^e
    nu, nu1, nu2 = -R + q*z*R1, -R1 + q*R1 + q*z*R2, -R2 + 2*q*R2 + q*z*R3
    a = [nu + q*te*R1, nu1 + q*(te1*R1 + te*R2), nu2 + q*(te2*R1 + 2*te1*R2 + te*R3)]
    X = [k + q*z*P1 + q*te*P1, q*P1 + q*z*P2 + q*(te1*P1 + te*P2), 2*q*P2 + q*z*P3 + q*(te2*P1 + 2*te1*P2 + te*P3)]
    w = [R*X[0] + P*a[0], R1*X[0] + R*X[1] + P1*a[0] + P*a[1],
         R2*X[0] + 2*R1*X[1] + R*X[2] + P2*a[0] + 2*P1*a[1] + P*a[2]]
    n = [-M + q*z*M1 + q*te*M1, -M1 + q*M1 + q*z*M2 + q*(te1*M1 + te*M2)]
    return a + w + n

if __name__ == "__main__":
  for k2 in (0.01, 0.1):
      bg = BG(k2)
      print('k2', k2, 'background residuals of (2.18)-(2.21):')
      for y in (-0.05, -0.7, -3.0, -12.0):
          z, b, _ = bg.at(y)
          print('  y=%6.2f' % y, np.array(bg_f(z, bg.k, *b), float))
          for kind, sig in (('T', -1.0), ('S', -1.0), ('G', -1.0), ('G', -1 + 2*k2), ('G', -k2), ('G', -0.5)):
              v = np.array(exact(bg, y, kind, sig)); L = np.array(lin_f(z, sig, bg.k, *b), float)
              print('    %s sig=%+.3f rel residual E1..E4:' % (kind, sig), np.abs(L @ v)/(np.abs(L) @ np.abs(v) + 1e-300))
