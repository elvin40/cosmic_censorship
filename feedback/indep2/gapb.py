"""jump of u* along j at fixed i: always halve the interval with the largest change of u* (a jump cannot be missed)"""
from gap import *
def best(T, P, wid, nmax):
    """T(j, guess, half width) -> (A, u*).  P: dict j -> (A, u*)"""
    for _ in range(nmax):
        K = sorted(P); D = [abs(P[b][1]-P[a][1]) for a, b in zip(K, K[1:])]; k = int(np.argmax(D)); a, b = K[k], K[k+1]
        if b-a <= wid: break
        m = (a+b)/2; P[m] = T(m, (P[a][0]+P[b][0])/2, abs(P[a][0]-P[b][0])*.1)
    K = sorted(P); D = [abs(P[b][1]-P[a][1]) for a, b in zip(K, K[1:])]; k = int(np.argmax(D)); return K[k], K[k+1], len(P)
def job(a):
    i, res, wid, tol, nmax = a; P = {}
    for r in map(json.loads, open('gap.jsonl')):
        if r['i'] == i and r['res'] == res: P |= {p[0]: tuple(p[1:]) for p in r['path']}
    def T(j, A, w): t = thr2(lambda A: run(data(cc(i, j), A), R0, **RES[res]), A, max(w, 4*tol), tol); return t[0], (t[3] or (0, np.nan))[1]
    if len(P) < 2:                                              # start bracket from a fit of the jump curve found so far
        r = {x['i']: x for x in map(json.loads, open('gap.jsonl')) if x['res'] == res and x['wid'] < 1e-7 and x['gap'] > 1e-4 and abs(x['i']-i) < .015}; r = [r[k] for k in sorted(r)]
        x = np.array([q['i']-i for q in r]); d = min(2, len(r)-1); j0 = np.polyfit(x, [q['j'] for q in r], d)[-1]; A0 = np.polyfit(x, [q['A'] for q in r], d)[-1]
        for j in (j0-3e-5, j0+3e-5): P[j] = T(j, A0, 1e-5)
    n0 = len(P); a, b, n = best(T, P, wid, nmax)
    return dict(i=i, res=res, wid=b-a, j=(a+b)/2, A=P[a][0], ul=P[a][1], ur=P[b][1], gap=P[a][1]-P[b][1], new=n-n0, path=[(k, *P[k]) for k in sorted(P)])
if __name__ == '__main__':
    with Pool(8) as p:
        for r in p.imap_unordered(job, json.loads(sys.argv[1])):
            open('gap.jsonl', 'a').write(json.dumps(r)+'\n'); print({k: v for k, v in r.items() if k != 'path'}, flush=True)
