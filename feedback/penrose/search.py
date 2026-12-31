"""Minimise 1 - bound(A_min,J)/M^2 over two-puncture twist data. One JSON per configuration; finished ones are skipped.
Usage: search.py NAME-FILTER WORKERS"""
import os
os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys, json, time, itertools, multiprocessing as mp
import numpy as np
from scipy.optimize import minimize
from solver import Data, margin, bound
NK, NL = 3, 4                                  # free coefficients per function: 1/x degree < NK, y degree < NL

def unpack(v, mu1, mu2):
    """v = (M1, chi1, M2, chi2, cq, cw); each hole carries the Kerr q and omega with a = chi*M"""
    M1, x1, M2, x2 = v[:4]
    n = NK * NL
    return dict(mu1=mu1, mu2=mu2, J1=x1 * M1**2, J2=x2 * M2**2, kerr1=(M1, x1 * M1), kerr2=(M2, x2 * M2),
                cq=v[4:4 + n].reshape(NK, NL), cw=v[4 + n:4 + 2 * n].reshape(NK, NL))

def evaluate(v, mu1, mu2, ns=24, nh=32, full=False):
    try:
        with np.errstate(all='ignore'):
            d = Data(unpack(v, mu1, mu2), ns, ns); h = d.horizon(0, nh)
    except (ValueError, np.linalg.LinAlgError): return None
    if h is None or not np.isfinite(h[0]) or d.M <= 0: return None
    m = margin(d, h)
    if full: return dict(M=d.M, J=d.J, A=h[0], kind=h[1], areas=[float(q[0]) for q in h[2]], margin=float(m[0]), plain=float(m[1]),
                         branch=float(h[0] / (8 * np.pi * abs(d.J))) if d.J else None)
    return m[0], h[1]

def run(job):
    name, mu1, mu2, kind, seed, amp = job
    f = f'runs/{name}.json'
    if os.path.exists(f): return name
    rng = np.random.default_rng(seed); n = NK * NL; t0 = time.time()
    for _ in range(60):                         # random start of the requested horizon type
        v0 = np.concatenate([[mu1 * rng.uniform(1, 1.6), rng.uniform(-.9, .9), mu2 * rng.uniform(1, 1.6), rng.uniform(-.9, .9)], amp * rng.normal(size=2 * n)])
        v0[4 + n:] *= max(mu1, mu2)**2
        e = evaluate(v0, mu1, mu2)
        if e and e[1] == kind: break
    else:
        json.dump(dict(name=name, failed='no start'), open(f, 'w')); return name
    best = [e[0], v0.copy()]; cnt = [0]
    def obj(v):
        cnt[0] += 1
        e = evaluate(v, mu1, mu2)
        if e is None or e[1] != kind: return 1.
        if e[0] < best[0]: best[:] = [e[0], v.copy()]
        return e[0]
    c = 3. ; w = 3. * max(mu1, mu2)**2
    bnd = [(.3 * mu1, 4 * mu1 + .5), (-.97, .97), (.3 * mu2, 4 * mu2 + .5), (-.97, .97)] + [(-c, c)] * n + [(-w, w)] * n
    for restart in range(3):
        r = minimize(obj, np.clip(best[1], *np.array(bnd).T), method='L-BFGS-B', bounds=bnd, options=dict(maxiter=40, eps=1e-5, maxfun=1500))
        if time.time() - t0 > 900: break
    out = dict(name=name, mu1=mu1, mu2=mu2, kind=kind, seed=seed, start=float(e[0]), v=list(map(float, best[1])), evals=cnt[0], sec=time.time() - t0,
               low=evaluate(best[1], mu1, mu2, 24, 32, True), mid=evaluate(best[1], mu1, mu2, 36, 44, True), high=evaluate(best[1], mu1, mu2, 48, 56, True))
    json.dump(out, open(f + '.tmp', 'w')); os.replace(f + '.tmp', f)
    return name

jobs = []
# separation in units of the holes is set by mu (punctures are at z=+-1)
for (mu1, mu2), kind, seed, amp in itertools.product([(.1, .1), (.3, .3), (.5, .5), (.6, .2), (.6, .05), (1., 1.), (2., 2.), (2., .5), (2.5, .1)], ('separate', 'common'), range(3), (.0, .3)):
    if kind == 'separate' and (mu1, mu2) in [(1., 1.), (2., 2.)] or kind == 'common' and mu1 < 2: continue
    jobs.append((f'tw_{kind[:3]}_{mu1}_{mu2}_{seed}_{amp}', mu1, mu2, kind, seed, amp))
if __name__ == '__main__':
    os.makedirs('runs', exist_ok=True)
    if sys.argv[1] == 'time':
        t = time.time(); v = np.concatenate([[.5, .3, .5, .3], np.zeros(24)]); print(evaluate(v, .5, .5, full=True), time.time() - t)
        t = time.time(); print(evaluate(v, .5, .5, 48, 56, full=True), time.time() - t)
        t = time.time(); print(evaluate(v, 2., 2., full=True), time.time() - t); sys.exit()
    J = [j for j in jobs if sys.argv[1] in j[0]]
    print(len(J), 'jobs')
    with mp.Pool(int(sys.argv[2])) as p:
        for n in p.imap_unordered(run, J):
            d = json.load(open(f'runs/{n}.json')); print(n, d.get('failed') or (d['start'], d['low']['margin'], (d['high'] or {}).get('margin'), d['evals'], round(d['sec'])), flush=True)
