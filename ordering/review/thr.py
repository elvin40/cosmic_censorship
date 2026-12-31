"""Asymptotically flat family h=A(r+r^2/2)exp(-r^6): global collapse threshold A* versus K2 radius R_K and v_c."""
import sys;sys.path.insert(0,'..');sys.dont_write_bytecode=True
import numpy as np
from evo import Ops
from num import vc,run
f0=lambda r:(r+r*r/2)*np.exp(-r**6)
r=np.linspace(0,2,400001);h=f0(r);d2=np.gradient(np.gradient(h,r),r);RK=r[1:][(d2[1:]<0)][0];print('R_K (h2>=0 up to)',RK)
from evo import evolve
for N in(64,96):
    o=Ops(N)
    # smallest A with v_c<=R_K : ray R_K does not arrive
    def bis(g,a,b,n=16):
        for _ in range(n):
            c=(a+b)/2
            if g(c):b=c
            else:a=c
        return b
    Ac=bis(lambda A:run(o,lambda r:A*f0(r),RK)[0]!=-1,.5,20)
    from shells import run as srun
    As=bis(lambda A:srun(A*f0(o.x*2.2),2.2,N)[0]!=-1,.2,20)
    print('N',N,'A_c (ray R_K trapped above)',Ac,' global threshold A*',As,flush=True)
