import time, json
from thr import *
for (n, tol, cfl) in ((8, 1e-6, 1.), (10, 1e-8, 1.), (12, 1e-10, .7)):
    t = time.time(); go = lambda A: run(gauss(A, 2., .5), 5., n=n, tol=tol, cfl=cfl)
    lo, hi, ol, oh = bisect(go, .05, .3)
    H = ol[3]; E = extrema(H[:, 0], H[:, 1]); 
    print(n, tol, 'A*=%.16f'%lo, 'time %.1f steps %d'%(time.time()-t, ol[-1]), 'u at end of collapse run', oh[1]); print(' u_ext', E[:, 0], '\n phi_ext', E[:, 1])
    for k in range(3, len(E)+1):
        us = ustar(E[k-3:k, 0]); print('  ustar %.12f'%us, 'T spacings', np.diff(-np.log(us-E[:k, 0][E[:k, 0] < us])))
    if n > 8:
        ds = 10**-np.arange(2, 12, .1); y = []
        for d in ds:
            H = go(lo*(1-d))[3]; y.append(np.log(np.abs(H[:, 4]).max()))
        x = -np.log(ds); M = np.stack([x**0, x, np.cos(2*np.pi*x*2*.374/3.4455), np.sin(2*np.pi*x*2*.374/3.4455)], 1)
        s = slice(20, 90); c = np.linalg.lstsq(M[s], np.array(y)[s], rcond=None); print('exponent', c[0], 'res', c[1])
