import numpy as np
from helicity import hel
for k in (4.,9.):
    n=64; f=2*np.pi*np.arange(n)/n
    v=np.array([hel(1,k,x)[(1,-1)] for x in f]); c=np.fft.fft(v)/n
    print("kappa",k); print({m:np.round(c[m],7) for m in range(-6,7)})
