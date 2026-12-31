"""Same as tip.py with cutoff rmin=1e-5: is the tip universal, and does it approach the k-self-similar cone values mu=k^2/(1+k^2), theta=1/k at some k?"""
import sys;sys.path.insert(0,'..');sys.dont_write_bytecode=True
import numpy as np
from evo import Ops
from convex import rk
from num import D
def go(o,f,v,rec=None,rmin=1e-5):
    h=f(o.x*v);R=v;t=list(rec or [])
    out=[]
    while R>rmin*v:
        b,g,gb=o.geo(h);mu=1-gb[-1]/g[-1]
        if t and R<t[0]*v: out.append((t.pop(0),mu,b[-1],-(o.J@(gb*o.B@h))[-1]/gb[-1],(o.D@h)[-1]))
        if mu>.95: return 1,out
        if R<.01*v and mu<.03: return -1,out
        h,R=rk(o,h,R,min(8./o.N**2,1./o.N)*R/gb[-1])
    return -1,out
for k in('r','r^2','K2 not K3 bump'):
    for N in(64,96):
        o=Ops(N);f=D[k];a,b=0,1.6
        for _ in range(46 if N==64 else 40):
            c=(a+b)/2
            if go(o,f,c)[0]==1:b=c
            else:a=c
        print(k,N,'%.10f'%a)
        for x in go(o,f,a,[.3,.1,.03,.01,3e-3,1e-3,3e-4,1e-4])[1]: print('   r/v %.0e mu %.4f theta %.4f zeta %.4f rh1 %.1f'%x,flush=True)
