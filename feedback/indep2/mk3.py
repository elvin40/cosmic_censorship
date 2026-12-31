"""next stage base: python mk3.py file c side u* T_s T_end xmax out half_period [sg]"""
import sys
from state import *; from stage import go, thr, make
F, c, side, us, Ts, Te, xm, out, P = sys.argv[1], float(sys.argv[2]), sys.argv[3], *map(float, sys.argv[4:8]), sys.argv[8], float(sys.argv[9]); sg = int(sys.argv[10]) if len(sys.argv) > 10 else 1
r = [x for x in map(json.loads, open(F)) if x['c'] == c and x['w'] <= 2e-8][-1]; b, a = r['b'+side], r['a'+side]
t = thr(r['name'], b, c, r['res'], a, 1e-14, 0., sg); f = lambda s: go(r['name'], t[2], b, c, r['res'], usnap=s)
T, tt, H, M, o = profiles(f, us, Ts-.5, Te, per=P); q = np.exp(-tt)
for k in range(0, len(T), 20): print('%.2f rho %.3f h0 %.3f h(C) %.3f a(C) %.3f mumax %.3f' % (T[k], q[k]*np.exp(T[k]), H[k, 0], H[k, 40], M[k, 40]/(1-M[k, 40]), M[k, :41].max()))
E = extrema(o[3][:, 0], o[3][:, 1]); print('u', E[:, 0]); print('T', (-np.log(abs(us-E[:, 0]))).round(3), 'phi', E[:, 1].round(3))
k = int(np.argmin(abs(T-Ts))); print('u, R', make(o, k, us, q[k], xm, out), 'r_C', q[k], 'u*-u', us-o[8][k][0], 'elements', len(np.load(out)['h']))
