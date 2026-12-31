import numpy as np
from sem import *
def bisect(go, lo, hi, tol=0., log=None):
    """go(A) -> run tuple. lo disperses, hi collapses."""
    ol = oh = None
    while hi-lo > tol*abs(hi):
        m = (lo+hi)/2
        if m <= lo or m >= hi: break
        o = go(m)
        if o[0] == 1: hi, oh = m, o
        elif o[0] == 0: lo, ol = m, o
        else: raise RuntimeError('code %d'%o[0])
    return lo, hi, ol, oh
def extrema(U, C, prom=.5):
    E = []; up = None; lo = hi = 0
    for j in range(1, len(C)):
        if C[j] > C[hi]: hi = j
        if C[j] < C[lo]: lo = j
        if up is not False and C[j] < C[hi]-prom: E.append(hi); lo = j; up = False; hi = j
        elif up is not True and C[j] > C[lo]+prom: E.append(lo); hi = j; up = True; lo = j
    out = []
    for i in E:                                                 # parabola through three points
        if 0 < i < len(C)-1:
            c = np.polyfit(U[i-1:i+2]-U[i], C[i-1:i+2], 2); d = -c[1]/2/c[0] if c[0] else 0; out.append((U[i]+d, np.polyval(c, d)))
    return np.array(out).reshape(-1, 2)
def ustar(ue):
    """accumulation time that makes the last spacings in T equal"""
    a, b, c = ue[-3:]; return (b*b-a*c)/(2*b-a-c)
