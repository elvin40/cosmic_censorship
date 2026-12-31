"""Convergence in N of the largest violation (relative) for K2/K3 and the order; stop at mu=0.8."""
import numpy as np, json
from evo import Ops
from convex import mind
out=[]
for N in(24,32,48,64,96):
    o=Ops(N);r=o.x;rng=np.random.default_rng(7);S=[];D=[];ends=[]
    for t in range(8):
        A=[1,1.5,2,2.5,3,3,3.5,4][t];a=rng.exponential(1,4)*A/4;b=rng.exponential(1,3)*A/20
        h=sum(a[n]*r**(n+1) for n in range(4));d=mind(o,[h,h+sum(b[n]*r**(n+1) for n in range(3))],[1.,1.],mumax=.8)
        S.append(min(d['single']));D.append(min(d['diff']));ends.append((d['end'],round(d['u'],3)))
    # K2 only: h''=.3+ (r-.4)-bump, polynomial of degree 8 with h'''<0 somewhere, h''>=0.05
    w=1+0*r;c=np.polynomial.Polynomial([-.5,1])                    # h''=eps+6*(1-4(r-.5)^2)^2
    q=np.polynomial.Polynomial([.05])+6*(1-4*c**2)**2;h=(q.integ().integ()+np.polynomial.Polynomial([0,.1]))(r)
    e=mind(o,[h,h+.2*r],[1.,1.],mumax=.8)
    out.append(dict(N=N,worst_single=S,worst_diff=D,ends=ends,K2only_single=e['single'],K2only_diff=e['diff'],K2only_end=(e['end'],e['u'])))
    json.dump(out,open('convex_conv.json','w'),indent=0);print(N,'single',min(S),'diff',min(D),ends,'K2only',np.round(e['single'],6),np.round(e['diff'],6),e['end'],round(e['u'],3),flush=True)
