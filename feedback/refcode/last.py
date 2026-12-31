"""Collapse confined to the last cell: data h=b v on [0,R] scaled so that the last ray is the first singular one (R below the critical ray of the full pulse). Compare the end of dispersal found by dn (code 0) and by ref."""
from lines import *;import dn
f=B['one pulse'][1]
for R in (1.2,1.6,2.):
    for N in (201,401,801):
        v,vp=lin(R,N);t=thr(v,vp,f(v),1e-13);lo,hi=.5*t,2*t
        while hi-lo>1e-13*hi:
            m=(lo+hi)/2
            if dn.run(v,m*f(v))[0]==0: lo=m
            else: hi=m
        q=dn.run(v,lo*f(v));z=dn.run(v,hi*f(v));k=dn.run(v,1.02*t*f(v));print('R %.1f N %d threshold ref %.9f dn %.9f rel %.1e | dn just below its threshold: K(last ray) %.3g max mu %.3f; just above: code %d'%(R,N,t,lo,lo/t-1,q[2][-1],q[4],z[0]),'| dn at 1.02 x ref threshold: code',k[0],flush=True)
