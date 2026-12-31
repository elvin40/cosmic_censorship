from lib import *
import time
# threshold of the core: use only labels up to R=2.2 so that the outer pulse plays no role
f=fam('one')
for R,N in ((2.2,801),(2.2,1601)):
    G=lambda n:ref.lin(R,n)
    lo,hi=.1,4.;t=time.time()
    for _ in range(50):
        m=(lo+hi)/2;T,C,v,last,n=trapped(f,m,G,N)
        if np.isfinite(T[0]): hi=m
        elif last>=N-1: lo=m
        else: hi=m
    print(R,N,lo,hi,T,time.time()-t,flush=True)
    for d in (1e-2,1e-3,1e-4,1e-5):
        T,C,v,last,n=trapped(f,hi*(1+d),G,N);print('  +',d,T,last,n)
        T,C,v,last,n=trapped(f,hi*(1-d),G,N);print('  -',d,T,last,n,np.nanmax(C[:,4]))
