from state import *; from stage import make; from gap import cc
i, j, A = 4.2393, -2.561494719819904, 1.3823230563248492; us = 3.6765
f = lambda s: run(data(cc(i, j), A), R0, usnap=s, **MID)
T, t, H, M, o = profiles(f, us, 1.5, 6.6); r = np.exp(-t)
for k in range(0, len(T), 15): print('%.2f rho %.3f h0 %.3f h(C) %.3f a(C) %.3f mumax %.3f' % (T[k], r[k]*np.exp(T[k]), H[k, 0], H[k, 40], M[k, 40]/(1-M[k, 40]), M[k, :41].max()))
k = int(np.argmin(abs(T-4.4))); print(make(o, k, us, r[k], 2.5, 's2base.npz'), 'r_C', r[k], 'elements', len(np.load('s2base.npz')['h']))
