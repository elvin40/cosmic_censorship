import sys
from multiprocessing import Pool
from fam import *
from loc import cc
def thr2(go, A, w, tol):
    """bisection from a guess A with half width w, bracket extended when needed"""
    lo, hi = A-w, A+w; k = 0
    while go(lo)[0] != 0: lo -= w*4**k; k += 1
    k = 0
    while go(hi)[0] != 1: hi += w*4**k; k += 1
    return bisect(go, lo, hi, tol)
def gap(a):
    i, jl, jr, wid, tol, res = a[:6]; Ag = a[6] if len(a) > 6 else None; go = lambda j: (lambda A: run(data(cc(i, j), A), R0, **RES[res]))
    P = {}
    for j in (jl, jr): t = thr2(go(j), Ag, 3e-5, tol) if Ag else threshold(cc(i, j), A0=1.1, fac=1.08, tol=tol, res=RES[res]); P[j] = (t[0], t[3][1])
    while jr-jl > wid:
        j = (jl+jr)/2; A = (P[jl][0]+P[jr][0])/2; w = max(abs(P[jl][0]-P[jr][0]), 4*tol)*.6
        t = thr2(go(j), A, w, tol); P[j] = (t[0], t[3][1])
        if abs(P[jr][1]-P[j][1]) > abs(P[jl][1]-P[j][1]): jl = j          # keep the half with the larger change of u*
        else: jr = j
    return dict(i=i, res=res, j=(jl+jr)/2, wid=wid, A=P[jl][0], ul=P[jl][1], ur=P[jr][1], gap=P[jl][1]-P[jr][1], path=sorted((k, *v) for k, v in P.items()))
RES = dict(LO=LO, MID=MID, HI=HI)
if __name__ == '__main__':
    F = 'gap.jsonl'; J = json.loads(sys.argv[1]); done = {(r['i'], r['res'], r['wid']) for r in map(json.loads, open(F))} if os.path.exists(F) else set()
    with Pool(8) as p:
        for r in p.imap_unordered(gap, [a for a in J if (a[0], a[5], a[3]) not in done]):
            open(F, 'a').write(json.dumps(r)+'\n'); print({k: v for k, v in r.items() if k != 'path'}, flush=True)
