"""Conformally flat two-puncture data with axial spins and axial momenta. The horizon is a true marginal surface (not minimal).
The area of the marginal surface is an upper bound for its minimal enclosure, so the margin printed here is a LOWER bound.
Usage: momentum.py SAMPLES WORKERS ; appends to momentum.jsonl and resumes."""
import os
os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
import sys, json, numpy as np, multiprocessing as mp
from solver import Data, bound

def ev(p, ns=28, nh=40):
    out = dict(p=p)
    try:
        with np.errstate(all='ignore'):
            d = Data(p, ns, ns); m2 = d.M**2 - (p['P1'] + p['P2'])**2
            out.update(E=float(d.M), m2=float(m2), J=float(d.J), Merr=float(d.Merr))
            for sg, n in ((1, 'fut'), (-1, 'past')):
                h = d.horizon(sg, nh)
                if h: out[n] = dict(A=float(h[0]), kind=h[1], margin=float(1 - bound(h[0], d.J) / m2), plain=float(1 - h[0] / 16 / np.pi / m2))
    except (ValueError, np.linalg.LinAlgError) as e: out['failed'] = str(e)
    return out

def job(i):
    r = np.random.default_rng(1000 + i)
    mu = 10**r.uniform(-1.3, .7); q = 10**r.uniform(-1.5, 0) if i % 5 else 0.
    m = (mu, mu * q)
    J = [r.uniform(-1.5, 1.5) * x * x * 10**r.uniform(-1, 1) for x in m]; P = [r.uniform(-1.5, 1.5) * x * 10**r.uniform(-1, .7) for x in m]
    if i % 3 == 1: P[1] = -P[0] if q else P[1]
    if i % 3 == 2: P = [0., 0.]
    p = dict(mu1=m[0], mu2=m[1], J1=J[0], J2=J[1], P1=P[0], P2=P[1])
    return dict(i=i, **ev(p))

if __name__ == '__main__':
    f = 'momentum.jsonl'; done = {json.loads(l)['i'] for l in open(f)} if os.path.exists(f) else set()
    with mp.Pool(int(sys.argv[2])) as pool, open(f, 'a') as o:
        for d in pool.imap_unordered(job, [i for i in range(int(sys.argv[1])) if i not in done]):
            o.write(json.dumps(d) + '\n'); o.flush()
