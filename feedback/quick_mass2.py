"""Radius of the first verified trapped sphere vs amplitude, two resolutions (ref.one, trap stop)."""
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/refcode')
from lines import *
d=np.r_[10**np.linspace(-3,0,19),1.5,2,3]
for name in ('one pulse','two opposite'):
    R,f=B[name][:2];rows=[]
    for N in (801,1601):
        v,vp=lin(R,N);h=f(np.maximum(v,1e-12));t=thr(v,vp,h,1e-10);r=[]
        for x in d:
            k,K,C,T=one(v,vp,t*(1+x)*h);r.append(T[2] if k==TRAP else np.nan)
        rows.append(np.array(r));print(name,N,'thr %.8f'%t,'\n  r_first:',' '.join('%.4f'%x for x in r),flush=True)
    a,b=rows;print('  cone label of first trapped sphere differs between grids by factor (max): %.2f; nondecreasing 801: %s, 1601: %s'%(np.nanmax(np.maximum(a/b,b/a)),bool(np.all(np.diff(a)>=0)),bool(np.all(np.diff(b)>=0))))
