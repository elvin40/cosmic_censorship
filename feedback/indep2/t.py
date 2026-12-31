import time
from thr import *
def go(A,**k): return run(gauss(A,2.,.5),5.,**k)
go(.1)
ref=None
for k in (dict(n=14,tol=1e-11,cfl=1),dict(n=12,tol=1e-10,cfl=1),dict(n=10,tol=1e-8,cfl=1),dict(n=10,tol=1e-8,cfl=2),dict(n=10,tol=1e-8,cfl=3),dict(n=10,tol=1e-8,cfl=4),dict(n=10,tol=1e-8,cfl=5),dict(n=10,tol=1e-7,cfl=3),dict(n=8,tol=1e-6,cfl=2),dict(n=8,tol=1e-6,cfl=3),dict(n=12,tol=1e-9,cfl=4),dict(n=16,tol=1e-9,cfl=4)):
    t=time.time(); o=go(.1813594,**k); E=extrema(o[3][:,0],o[3][:,1]); t=time.time()-t
    v=np.array([E[2,0],E[3,1],np.abs(o[3][:,4]).max(),o[3][:,2].max()]); ref=v if ref is None else ref
    print(k,o[0],o[-1],round(t,2),v-ref,flush=True)
