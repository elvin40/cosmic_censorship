"""mu, theta, r h' at the edge along the ray v_c (past cone of O) as r->0, two resolutions."""
import sys;sys.path.insert(0,'..');sys.dont_write_bytecode=True
import numpy as np
from evo import Ops
from convex import rk
from num import vc,D
for k in('r','r^2','r+20r^8'):
    for N in(48,64):
        o=Ops(N);f=D[k];v=vc(o,f,1.6,32);h=f(o.x*v);R=v;u=0;t=[.5,.2,.1,.05,.02,.01];print(k,N,'%.7f'%v,end=' ')
        while t and R>4e-3*v:
            b,g,gb=o.geo(h)
            if R<t[0]*v: print('| r/v %.2f mu %.3f th %.2f rh1 %.2f h1(0)/h1(r) %.3f'%(t.pop(0),1-gb[-1]/g[-1],b[-1],(o.D@h)[-1],(o.D@h)[0]/(o.D@h)[-1]),end=' ')
            h,R=rk(o,h,R,min(8./N**2,1./N)*R/gb[-1])
        print(flush=True)
