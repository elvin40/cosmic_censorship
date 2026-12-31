"""trajectories on both sides of the jump for finished stage lines: python look2.py file c [res]"""
from stage import *
F, c = sys.argv[1], float(sys.argv[2]); r = [x for x in map(json.loads, open(F)) if x['c'] == c][-1]; res = r['res']; sg = 1 if len(sys.argv) < 4 else int(sys.argv[3])
for b, a in ((r['b1'], r['a1']), (r['b2'], r['a2'])):
    t = thr(r['name'], b, c, res, a, 1e-14, 0., sg); ol = go(r['name'], t[2], b, c, res); oh = go(r['name'], t[3], b, c, res)
    for o in (ol, oh):
        E = extrema(o[3][:, 0], o[3][:, 1]); print('b', b, 'a', a, 'code', o[0], 'u*', t[1], 'maxmu', o[3][:, 2].max().round(4)); print('  u', E[:, 0]); print('  T', (-np.log(np.abs(t[1]-E[:, 0]))).round(2)); print('  phi', E[:, 1].round(3), flush=True)
