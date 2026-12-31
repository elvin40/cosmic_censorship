"""restart family: h_base(r) + a p0 + b p1 + c p2 on a cone taken from a tuned run.  nested search: a -> threshold, b -> jump of u*, c -> end of the jump curve"""
import sys
from multiprocessing import Pool
from fam import *
RES = dict(LO=LO, MID=MID, HI=HI)
BASE = {}
def base(name):
    if name not in BASE:
        z = np.load(name); BASE[name] = (z['h'], z['lp'], float(z['R']), float(z['s']))
    return BASE[name]
def go(name, a, b, c, res, usnap=()):
    h, lp, R, s = base(name); n = h.shape[1]; q = dict(RES[res])
    if q['n'] != n:                                             # change of order: exact upward, projection downward (tolerance of the target grid)
        X = getops(q['n'])[0]; V = np.polynomial.legendre.legvander(X, n-1)@getops(n)[7]; h = h@V.T
    X = getops(q['n'])[0]; d = .5**lp[0]; y = (lp[1]*d)[:, None]*R/s+d[:, None]*(X+1)/2*R/s
    return run(None, R, state=(h+a*np.exp(-2*y*y)+b*y*np.exp(-3*(y-.6)**2)+c*np.exp(-4*(y-1.2)**2), lp), usnap=usnap, **q)
def thr(name, b, c, res, a, w, tol, sg):
    """sg = +1 when large a collapses"""
    f = lambda A: go(name, sg*A, b, c, res); a = sg*a; lo, hi = a-w, a+w; k = 0
    while f(lo)[0] != 0: lo -= w*4**k; k += 1
    k = 0
    while f(hi)[0] != 1: hi += w*4**k; k += 1
    while hi-lo > tol:
        m = (lo+hi)/2; o = f(m)
        if m <= lo or m >= hi: break
        if o[0] == 1: hi = m; us = o[1]
        else: lo = m
    return sg*(lo+hi)/2, f(hi)[1], sg*lo, sg*hi
def best(T, P, wid, nmax):
    """always halve the interval with the largest change of u*, so a jump cannot be missed"""
    for _ in range(nmax):
        K = sorted(P); D = [abs(P[q][1]-P[p][1]) for p, q in zip(K, K[1:])]; k = int(np.argmax(D)); p, q = K[k], K[k+1]
        if q-p <= wid: break
        m = (p+q)/2; P[m] = T(m, (P[p][0]+P[q][0])/2, abs(P[p][0]-P[q][0])*.1)
    K = sorted(P); D = [abs(P[q][1]-P[p][1]) for p, q in zip(K, K[1:])]; k = int(np.argmax(D)); return K[k], K[k+1]
def jump(A):
    name, c, b1, b2, res, a, w, tol, sg, wid, nmax = A; T = lambda b, g, w: thr(name, b, c, res, g, max(w, 4*tol), tol, sg); P = {}
    P[b1] = T(b1, a, w); P[b2] = T(b2, a, w); b1, b2 = best(T, P, wid, nmax)
    return dict(name=name, c=c, res=res, b=(b1+b2)/2, wid=wid, w=b2-b1, a1=P[b1][0], a2=P[b2][0], b1=b1, b2=b2, u1=P[b1][1], u2=P[b2][1], gap=P[b1][1]-P[b2][1], path=[(k, *P[k]) for k in sorted(P)])
def dispatch(J, F, fn=jump, key=('name', 'c', 'res', 'wid')):
    done = {tuple(r[k] for k in key) for r in map(json.loads, open(F))} if os.path.exists(F) else set(); out = []
    J = [j for j in J if (j[0], j[1], j[4], j[9]) not in done]
    with Pool(8) as p:
        for r in p.imap_unordered(fn, J):
            open(F, 'a').write(json.dumps(r)+'\n'); print('c %.12g b %.12g w %.1e a %.12g u1 %.9f u2 %.9f gap %.3e n %d' % (r['c'], r['b'], r['w'], r['a1'], r['u1'], r['u2'], r['gap'], len(r['path'])), flush=True)
def make(o, k, us, rc, xmax, name):
    """cone k of the snapshots of run o; cut at a dyadic radius just above xmax r_C"""
    h, lp = o[6][k], o[7][k]; u, R = o[8][k]; m = 0
    while R*.5**(m+1) > xmax*rc: m += 1
    s = [e for e in range(len(h)) if lp[0][e] >= m and lp[1][e] < 2**(lp[0][e]-m)]
    assert sum(.5**(lp[0][e]-m) for e in s) == 1.
    np.savez(name, h=h[s], lp=np.array([[lp[0][e]-m for e in s], [lp[1][e] for e in s]]), R=R*.5**m, s=rc, u=u, us=us); return u, R*.5**m
if __name__ == '__main__':
    F = sys.argv[1]; dispatch(json.loads(sys.argv[2]), F)
