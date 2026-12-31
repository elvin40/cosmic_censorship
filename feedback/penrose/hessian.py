"""Second variation of the margin at Kerr (one puncture, fixed J). A negative eigenvalue would give a violation near Kerr."""
import json, numpy as np
from solver import Data, margin
NK, NL = 3, 4
def f(v, a, n, nh=48):
    p = dict(mu1=np.sqrt(1 - a * a) + v[0], mu2=0., J1=a, J2=0., kerr1=(1., a), cq=v[1:13].reshape(NK, NL), cw=v[13:].reshape(NK, NL))
    d = Data(p, n, n); return margin(d, d.horizon(0, nh))[0]
out = []
for a in (.3, .6, .8):
    for n in (32, 40):
        for e in (.04, .02):
            m = 25; I = np.eye(m) * e; f0 = f(np.zeros(m), a, n)
            P = [f(I[i], a, n) for i in range(m)]; Q = [f(-I[i], a, n) for i in range(m)]
            g = (np.array(P) - Q) / (2 * e)
            H = np.diag((np.array(P) + Q - 2 * f0) / e**2)
            for i in range(m):
                for j in range(i):
                    H[i, j] = H[j, i] = (f(I[i] + I[j], a, n) - P[i] - P[j] + f0 + f(-I[i] - I[j], a, n) - Q[i] - Q[j] + f0) / (2 * e * e)
            ev = np.linalg.eigvalsh(H)
            out.append(dict(a=a, n=n, step=e, f0=float(f0), gradmax=float(np.abs(g).max()), eig=ev.tolist()))
            print(a, n, e, 'f0', f0, 'max|grad|', np.abs(g).max(), 'lowest', ev[:4], 'highest', ev[-1], flush=True)
            json.dump(out, open('hessian.json', 'w'))
