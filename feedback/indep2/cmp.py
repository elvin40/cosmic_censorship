"""post-hoc comparison (not in the protocol) with the boundary value solution second/sol/second_grid.npz and, by the same method, with my own known solution
python cmp.py file c side u* T0 T1 sg res '[relative shifts of u*]'"""
import sys
from state import *; from stage import go, thr
F, c, side, us, T0, T1, sg, res, S = sys.argv[1], float(sys.argv[2]), sys.argv[3], *map(float, sys.argv[4:7]), int(sys.argv[7]), sys.argv[8], json.loads(sys.argv[9])
r = [x for x in map(json.loads, open(F)) if x['c'] == c and x['res'] == res][-1]; b, a = r['b'+side], r['a'+side]; t = thr(r['name'], b, c, res, a, 1e-14, 0., sg)[2]
z = np.load('../second/sol/second_grid.npz'); P = float(z['half_period']); X = np.linspace(0, 1, 41); Hb = np.array([np.interp(X, z['x'], h) for h in z['h']]); Mb = np.array([np.interp(X, z['x'], m) for m in 1-z['B']/z['G']]); n = len(Hb)
k = np.load('known.npz'); tk = k['t']; Pk = 1.7227; tg = np.linspace(tk[100], tk[100]+Pk, 173)[:-1]; Hk = np.array([np.interp(tg, tk, k['H'][:, j]) for j in range(41)]).T; Mk = np.array([np.interp(tg, tk, k['M'][:, j]) for j in range(41)]).T
def best(tt, H, M, Hb, Mb, P):
    n = len(Hb); full = np.concatenate([Hb, -Hb, Hb[:1]]); fm = np.concatenate([Mb, Mb, Mb[:1]]); g = np.arange(2*n+1)*P/n; q = []
    for s in np.arange(0, 2*P, .01):
        y = (tt+s) % (2*P); G = np.array([np.interp(y, g, full[:, j]) for j in range(41)]).T-H; N = np.array([np.interp(y, g, fm[:, j]) for j in range(41)]).T-M; q.append((G.std(), s, np.sqrt((N**2).mean())))
    return min(q)
for e in S:
    v = us*(1+e); T, tt, H, M, o = profiles(lambda s: go(r['name'], t, b, c, res, usnap=s), v, T0, T1, per=3.848); H = H[:, :41]; M = M[:, :41]
    print('u* %.6e  T %.2f-%.2f  rms h %.3f | second: rms h %.4f shift %.2f rms mu %.4f | known: rms h %.4f rms mu %.4f' % (v, T[0], T[-1], H.std(), *best(tt, H, M, Hb, Mb, P), *np.array(best(tt, H, M, Hk, Mk, Pk))[[0, 2]]), flush=True)
