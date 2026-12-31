import sys,time
from poly2 import *
k,lev=float(sys.argv[1]),int(sys.argv[2]);t0=time.time()
C,c,ys=build2(None if k<0 else k,levels=lev);print('k0',k,'levels',lev,solve(C.cons,c,tl=450),'%.0fs'%(time.time()-t0),flush=True);show(ys)
