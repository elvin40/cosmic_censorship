"""growth of small differences over one half period, d(T+H) = m d(T): python rates.py file c_ref side u* sg T0 H
first: change a only.  second: change b, a retuned to threshold.  third: change c, b and a retuned to the jump."""
import sys; from stage import *
F, cr, side, us, sg, T0, H = sys.argv[1], float(sys.argv[2]), sys.argv[3], *map(float, sys.argv[4:8])
R = [x for x in map(json.loads, open(F)) if x['w'] <= 2e-8 and x['res'] == 'MID']; r = [x for x in R if x['c'] == cr][-1]; nm = r['name']
TT = np.arange(T0, T0+12, .01)
def job(q):
    a, b, c, da = q; t = thr(nm, b, c, 'MID', a, 1e-13, 0., sg)[2]+da; o = go(nm, t, b, c, 'MID')[3]
    return np.interp(us-np.exp(-TT), o[:, 0], o[:, 1]), t
if __name__ == '__main__':
    b0, a0 = r['b'+side], r['a'+side]; P = {p[0]: p[1] for p in r['path']}; K = sorted(P, key=lambda b: abs(b-b0)); s = np.sign(b0-r['b']); K = [b for b in K if s*(b-b0) > 0 and 1e-8 < abs(b-b0) < 1e-3]
    Rc = sorted([x for x in R if x['c'] != cr], key=lambda x: abs(x['c']-cr))[:4]; da = (1e-6, 1e-8, 1e-10)
    J = [(a0, b0, cr, 0.)]+[(a0, b0, cr, d) for d in da]+[(P[b], b, cr, 0.) for b in K[:8]]+[(x['a'+side], x['b'+side], x['c'], 0.) for x in Rc]
    with Pool(8) as p: D = p.map(job, J, chunksize=1)
    L = ['first %.0e' % d for d in da]+['second %.1e' % (b-b0) for b in K[:8]]+['third %.1e' % (x['c']-cr) for x in Rc]; n = int(H/.01)
    for l, (C, _) in zip(L, D[1:]):
        d = C-D[0][0]
        for w in ((.2, 1.2), (.7, 1.7), (1.2, 2.2), (1.7, 2.7), (2.2, 3.2), (3.2, 4.2)):
            q = slice(int(w[0]*100), int(w[1]*100)); x = d[q]; y = np.interp(TT[q]+H, TT, d); m = x@y/(x@x); cc = x@y/np.sqrt((x@x)*(y@y))
            if abs(y).max() < .3 and abs(cc) > .8 and abs(x).max() > 1e-10: print('%-16s T %.1f-%.1f to +H: factor %.4g rate %.3f correlation %.4f  max d %.1e' % (l, T0+w[0], T0+w[1], m, np.log(abs(m))/H, cc, abs(y).max()), flush=True)
