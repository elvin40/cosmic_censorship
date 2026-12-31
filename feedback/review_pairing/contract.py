"""6.3.1: G(h)=h-(e/2)(1+tanh((h-l)/w)), e<2w, is nondecreasing with slope <=1. h = 0.9999 x threshold (disperses). Does G(h) disperse?"""
from confL import *
P=rnd(np.random.default_rng(14),lin(2000),'echo2');H=CS(lin(2000),P);l=1.5950
for nm,N in (('dn',400),('dn',800),('dn',1600),('red',800),('red',1600)):
    v=lin(N);u=np.r_[v,1+(v[-1]-v[-2])*np.arange(1,3)]
    out=(lambda h:dn.run(v,h,.9995)[0]) if nm=='dn' else (lambda h:red.q(v[1:],h[1:])[0])
    h=H(v);lo,hi=.9,1.1
    while hi-lo>1e-10: m=(lo+hi)/2;lo,hi=(lo,m) if out(m*h) else (m,hi)
    h=h*lo*.9999;o=[]
    for w in (.01,):
        for e in (0,.001,.002,.004,.008,.015): g=h-e/2*(1+np.tanh((h/lo/.9999-l)/w));o.append((e,'K %.3f'%dn.run(v,g,.9995)[2][-1] if out(g)==0 else 'COLLAPSE'))
    print(nm,N,'threshold %.6f'%lo,o,flush=True)
