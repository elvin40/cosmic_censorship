"""NUMERICAL: is the pointwise polar condition feasible at a single frozen time, for growing l? (the weight and its time derivative are free: a necessary condition for a periodic weight of this degree)"""
from pcert import *
for l in (4,6,10,20,40):
    for sg in (0.,2.):
        t=time.time(); r=problem(l*(l+1),[sg],nh=1,dw=8,dk=10,ns=16); print('l',l,'sg',sg,'theta',r[0],'%.0fs'%(time.time()-t),flush=True)
