"""Two separate horizons: minimise R = margin / beta, beta = A_small/(A_1+A_2), over all parameters
(mu1, mu2, two Kerr-type masses and spins, 24 free coefficients in q and omega). Usage: ratio.py WORKERS [wide]
wide: restart from the five best verified runs with mu1, mu2 <= 6 and coefficients up to 5."""
import os
os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
import sys, json, time, numpy as np, multiprocessing as mp
from scipy.optimize import minimize
from search import evaluate

def R(u, ns=32, nh=36, full=False):
    e = evaluate(phys(u), np.exp(u[0]), np.exp(u[1]), ns, nh, True)
    if e is None or e['kind'] != 'separate': return None if full else 50.
    if e['branch'] is not None and e['branch'] < 1: return None if full else 50.   # below 8 pi |J|: proved, M^2 >= |J|
    b = min(e['areas']) / e['A']
    e.update(beta=b, R=e['margin'] / b)
    return e if full else e['R']

def phys(u):
    m1, m2 = np.exp(u[0]), np.exp(u[1])
    v = u[2:].copy(); v[0] *= m1; v[2] *= m2; v[16:] *= max(m1, m2)**2
    return v

def run(seed):
    wide = seed >= 100
    f = f'runs/ratio_{seed}.json'
    if os.path.exists(f): return
    r = np.random.default_rng(seed); t0 = time.time()
    lo = np.r_[np.log(.05), np.log(.02), .3, -.97, .3, -.97, -2 * np.ones(24)]; hi = np.r_[np.log(4.), np.log(1.), 3., .97, 3., .97, 2 * np.ones(24)]
    if wide:
        lo[6:], hi[6:] = -5, 5; hi[:2] = np.log(6.)
        old = json.load(open(f'runs/ratio_{(1, 8, 7, 2, 0)[(seed - 100) % 5]}.json'))['u']
    while True:
        if wide:
            u = np.array(old) + (.02 * r.normal(size=30) if seed >= 105 else 0); u = np.clip(u, lo, hi)
            if R(u) < 50: break
            continue
        u = np.r_[r.uniform(np.log(.3), np.log(3.5)), r.uniform(np.log(.03), np.log(.5)), r.uniform(1, 1.5), r.uniform(-.8, .8), r.uniform(1, 1.5), r.uniform(-.8, .8), (.2 if seed % 2 else 0) * r.normal(size=24)]
        if R(u) < 50: break
    best = [R(u), u]; start = best[0]
    def obj(w):
        if time.time() - t0 > (1500 if wide else 1200): raise TimeoutError
        x = R(w)
        if x < best[0]: best[:] = [x, w.copy()]
        return x
    try:
        for k in range(6):
            b0 = best[0]; minimize(obj, best[1], method='L-BFGS-B', bounds=list(zip(lo, hi)), options=dict(maxiter=60, eps=1e-5))
            if b0 - best[0] < 1e-4: break
    except TimeoutError: pass
    json.dump(dict(seed=seed, start=start, best=best[0], u=best[1].tolist(), sec=time.time() - t0, checks=[R(best[1], n, h, True) for n, h in ((32, 36), (44, 48), (56, 60))]), open(f, 'w'))

if __name__ == '__main__':
    with mp.Pool(int(sys.argv[1])) as p:
        for _ in p.imap_unordered(run, range(100, 110) if len(sys.argv) > 2 else range(24)): pass
