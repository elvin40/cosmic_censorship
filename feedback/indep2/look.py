import sys
from gap import *
i, j, A, w = map(float, sys.argv[1:5]); res = RES[sys.argv[5]]
t = thr2(lambda A: run(data(cc(i, j), A), R0, **res), A, w, 0.)
print('A %.17g us %.12f' % (t[0], t[3][1]))
for o in (t[2], t[3]):
    H = o[3]; us = t[3][1]; E = extrema(H[:, 0], H[:, 1]); T = -np.log(np.where(E[:, 0] < us, us-E[:, 0], np.nan))
    print(o[0], 'T', T.round(3), '\n phi', E[:, 1].round(3), 'max mu', H[:, 2].max())
