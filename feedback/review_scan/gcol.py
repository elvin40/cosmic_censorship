"""Item 6: is gbar on the outer ray unbounded when a trapped sphere forms (SCAN 5.5.3, REDSHIFT 3.5.1)? Stop at mu=1-10^-k; print gbar(outer ray), 1-mu, R-r at the maximum of mu, sup K."""
import sys,numpy as np
sys.path.insert(0,'../redshift');sys.path.insert(0,'../scan')
import red,lines
from red import *
P=.227777427554514
for nm,R,f,ss in (('L1',3.,lambda r:gauss(r,P,.35),(1.5,2.5)),('L14',11.,lines.L['L14'][1],(1.2,)),('L5',5.2,lines.L['L5'][1],(1.0,))):
    for s in ss:
        for N in (1000,2000,4000):
            r=grid(R,N);h=s*f(r)
            for k in (1,2,3,4,5,6):
                a=q(r,h,1-10.**-k);n=a[1]
                # state at the stop: rerun with one snapshot on the last arrived cone is not needed: Gm is the sup of gbar on the outer ray up to the stop
                print(nm,'s',s,'N',N,'stop 1-mu=1e-%d'%k,'code',a[0],'max mu %.10f'%a[4],'sup gbar outer %.6f at u=%.5f'%(a[2],a[3]),flush=True)
