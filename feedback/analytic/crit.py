"""Truncated criterion: smallest x=sigma/sigma* with sum_{n<=m} W_n(v) x^n = 1 for some ray v (upper bounds of the threshold if all W_n>=0). Uses out/zero_*_301.npz."""
import numpy as np,glob,ser
T=[]
for f in sorted(glob.glob('out/zero_*_301.npz')):
    C=np.load(f)['C'];W=-ser.expm(C);W[:,0]=0;r=[]
    for m in (1,2,3,5,10,20,40):
        lo,hi=0.,50.
        for _ in range(60):
            x=(lo+hi)/2
            if (W[:,1:m+1]@x**np.arange(1,m+1)).max()<1: lo=x
            else: hi=x
        r.append(lo**.5)
    T.append(r);print(f[9:-8],' '.join('%.3f'%q for q in r))
T=np.array(T);print('s/s* bound, median',np.median(T,0).round(3),'min',T.min(0).round(4),'max',T.max(0).round(3))
