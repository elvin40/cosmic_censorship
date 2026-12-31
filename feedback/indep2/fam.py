from thr import *
import json, os
P0 = 3.4455; R0 = 7.; SH = ((1.2, .5), (2.2, .6), (3.4, .8))
LO = dict(n=8, tol=1e-6, cfl=4.); MID = dict(n=10, tol=1e-8, cfl=3.); HI = dict(n=12, tol=1e-10, cfl=1.5)
try: UN = np.array(json.load(open('units.json')))
except FileNotFoundError: UN = np.ones(3)
def data(c, A):
    fs = [gauss(1., *s) for s in SH]
    return lambda r: A*sum(a*u*f(r) for a, u, f in zip(c, UN, fs))
def threshold(c, A0=.25, fac=1.1, tol=1e-9, res=LO, br=None, R=R0):
    go = lambda A: run(data(c, A), R, **res)
    if br: lo, hi = br
    else:
        hi = A0
        while go(hi)[0] != 1:
            hi *= fac
            if hi > 30: return None
        lo = hi/fac
    return bisect(go, lo, hi, tol)
def summary(ol, oh):
    """u at end of the collapse run, extrema before it, phase of the last clean maxima"""
    us = oh[1]; E = extrema(ol[3][:, 0], ol[3][:, 1]); E = E[E[:, 0] < us]
    return us, E
if __name__ == '__main__':
    UN = np.ones(3); U = []
    for i in range(3):
        lo, hi, ol, oh = threshold(np.eye(3)[i], A0=.02, tol=1e-6); U.append(lo); print(i, lo, summary(ol, oh)[0])
    json.dump(U, open('units.json', 'w'))
