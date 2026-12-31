"""What limits the resolved gap on the slow lines: outcome code and smallest cell count just above the grid threshold."""
from gap import *
for nm in ('ker','rnd9','power1.50','rnd14'):
    k=[i for i in range(48) if lines(i)[0]==nm][0];R,f=lines(k)[1]
    for c,N in (('dn',1000),('ev',1000)):
        v=np.linspace(0,R,N+1) if c=='dn' else ev.grid(R,N);h=f(v+1e-300);run=(lambda s:dn(v,s*h)) if c=='dn' else (lambda s:(lambda q:(q[0],int(q[4])))(ev2(v,s*h,.995)))
        lo,hi=.01/np.abs(h).max(),100/np.abs(h).max()
        while run(lo*1.1)[0]==0: lo*=1.1
        hi=lo*1.1
        for _ in range(50):
            m=(lo+hi)/2
            if run(m)[0]==0: lo=m
            else: hi=m
        print(nm,c,N,'above:',[('%.0e'%e,)+tuple(int(z) for z in run(lo*(1+e))) for e in 10.**np.arange(-9,-1,.5)],'below:',[('%.0e'%e,)+tuple(int(z) for z in run(lo*(1-e))) for e in 10.**np.arange(-9,-1,1.)],flush=True)
