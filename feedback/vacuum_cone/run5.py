# threshold of the family B = p r^2 exp(-r^2) on the first outgoing cone; then geometry of the near-critical solution
import sys,time,numpy as np; from crit5 import *
N=int(sys.argv[1]); t=time.time(); rout=8.
for stage,n in((0,34),(1,60)):
    lo,hi=1.325,1.345
    for _ in range(n):
        m=(lo+hi)/2; o,u,l=evolve(m,N,rout)
        if o>0: hi=m; lh=l; uh=u
        else: lo=m
        if hi-lo<4e-16*hi: break
    print('stage',stage,repr(lo),repr(hi),'u',uh,'label',lh,'rout',rout,round(time.time()-t,1),flush=True)
    if stage==0: rout=float(sys.argv[2])*lh
np.save(f'st_{N}.npy',[lo,hi,rout,uh,lh])
