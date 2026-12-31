# infimum of W4/K2^2 in the limit problem lambda=0 (data near the last ray), refined grids
from parts import *
import sys
for r,n,hi in ((2,16,5),(1.5,24,8),(1.3,36,12),(1.2,46,16)):
    e=np.concatenate([[0],r**np.arange(n)])/r**(n-hi)
    from gform import tensor
    I,k=tensor(e);c,g=minim(I,k,5);c-=.5;np.savez(f'min_{r}.npz',e=e,g=g)
    print(r,n,'c=%.5f'%c,flush=True)
i=np.argmax(abs(g*e[1:]));g=g*np.sign(g[i]);xm=np.sqrt(np.maximum(e[:-1],e[1]/2)*e[1:])
print('x, x g(x), J');J=np.cumsum(g*np.diff(e))
for q in range(0,n,2):print('%.4f %.4f %.4f'%(xm[q],xm[q]*g[q],J[q]))
