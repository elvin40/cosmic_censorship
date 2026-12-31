"""(1) Resolution check of the naked alternating interiors with negative mean of a1. (2) Sign of <h,S>_Q on random profiles."""
from ensemble import *
for f,A in ((3,1.),(4,1.),(4,1.4)):
    for n in (300*f,600*f):
        P=f*P0; U=np.arange(n)*P/n; S=march(A*np.cos(2*np.pi*U/P),P,L=50.); C=cone(S); av,mi=crit(S,ns=25 if n%50==0 else 12); print('P/P0 %d A %.1f n %d <a> %.5f'%(f,A,n,C['a'].mean()),naked(C,P),'mean a1',np.round(av,4),flush=True)
    r=[]
    for m,dt in ((240,.004),): t=np.arange(m)*P/m; ze=np.interp(t,C['t']-C['t'][0],C['ze'],period=P); r.append(core.rays(core.series(ze,P,12),dt=dt)[:4])
    print('   finer nakedness run',r)
from blocks import *
rs_=np.random.default_rng(3); o=Ops(48); F=qfac(o); neg=0; mn=9
for k in range(3000):
    c=rs_.normal(size=12)*np.exp(-rs_.uniform(.1,.8)*np.arange(12)); h=np.polynomial.chebyshev.chebval(2*o.x-1,c); h=(h-h.mean())*rs_.uniform(.2,2.5)/np.ptp(h); T,M,S,_=ops(o,h); q=(F@h)@(F@S)/((F@h)@(F@h)); mn=min(mn,q); neg+=q<=0
print('random profiles: <h,S>_Q<=0 in %d of 3000, smallest ratio %.3f'%(neg,mn))
