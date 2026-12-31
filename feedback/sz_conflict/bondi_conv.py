"""Convergence of bondi.py: n = 200, 400, 800 points per unit of log distance, two bump shapes, second-order Richardson value.
Local rate = log of the ratio of d(2m/r) at S and S+1. Transients decay like exp(-S), so the late values matter."""
import numpy as np
from multiprocessing import Pool
from bondi import run
star = {0.02: 0.040718605, 0.05: 0.103729799, 0.1: 0.210372299}; q = np.arange(3, 12); bumps = ((.45, .08), (.6, .06)); SM = 11.2
def job(a):
    k2, n, b = a; o = run(k2, n, SM, b); return np.interp(q, o[:, 0], np.log(abs(o[:, 2])))
if __name__ == '__main__':
    A = [(k, n, b) for n in (800, 400, 200) for k in star for b in bumps]
    with Pool(8) as P: R = dict(zip(A, P.map(job, A, 1)))
    for k in star:
        print(f'k2={k}: shooting rate {star[k]:.5f}, 2k^2 = {2*k:.3f}. Local rate for S -> S+1, S = 3..10')
        for b in bumps:
            r = [R[k, n, b] for n in (200, 400, 800)]; e = r[2] + (r[2] - r[1]) / 3
            for l, v in zip(('n=200', 'n=400', 'n=800', 'extrapolated'), (*r, e)): print(f'   bump {b} {l:13s}', ' '.join('%.5f' % x for x in np.diff(v)), flush=True)
