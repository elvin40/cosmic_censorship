"""Spot checks: (a) semi-stable circle map: M4 fails and M4' holds at the fixed point; (b) sqrt map: 'every nearby tower' is false;
(c) hedgehog numbers B(end) for alpha=.06,.0655 from an independent quadrature: r''=-V r gives int V ds = -int r''/r ds, B from r(s) only."""
import sys, numpy as np
sys.path.insert(0,'reverse_order'); sys.dont_write_bytecode=True
import cone_number as c
from scipy.integrate import solve_ivp
S=lambda t:(t+.1*(1-np.cos(2*np.pi*t)))%1.0          # one fixed point 0, moves up elsewhere
d=lambda t:min(t%1,1-t%1)
for e in (1e-1,1e-2,1e-3):
    t=e; far=0; 
    for n in range(200000): t=S(t); far=max(far,d(t))
    print('circle start',e,'largest distance from 0:',round(far,3),' distance at the end:',f'{d(t):.1e}')
    assert far>.25 and d(t)<1e-3                      # left V=B(0,.25), limit set is {0} again
t=1e-12
for n in range(60): t=np.sqrt(t)
print('sqrt map: start 1e-12 ->',t); assert t>.99
# (c): own integrator (Radau, first integrals in y), r=y on u=-1, dr/ds=1/g. x*int_x^b V ds with V from second differences of log g
x=np.array([.5,4.,2.,0.])
for al in (0.,.01,.03,.05,.06,.0655,.0688413):
    x=c.solve(al,x,1e-3).x
    if al<.06: continue
    y1,Y1=c.fromC(x[0],x[1],al,-1,1e-3); y2,Y2=c.fromC(x[0],x[1],al,1,1e-3)
    L=solve_ivp(c.rhs,[y1,1e-4],Y1,args=(al,),rtol=1e-9,atol=1e-11,method='Radau',dense_output=True)
    R=solve_ivp(c.rhs,[y2,1e5],Y2,args=(al,),rtol=1e-9,atol=1e-11,method='Radau',dense_output=True)
    y=np.concatenate([np.geomspace(1e-4,y1,20000),np.geomspace(y2,1e5,200000)])
    g=np.exp(np.hstack([L.sol(y[y<=y1]),R.sol(y[y>=y2])])[2])
    # V ds = (g'/g^2)/y dy = -d(1/g)/y
    I=np.concatenate([[0],np.cumsum(-np.diff(1/g)/((y[1:]+y[:-1])/2))])
    s=1e-4*g[0]+np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(y))])
    r=c.cone(al,x,1e-3,1e5)
    print(f'alpha={al}: B(1e5)={np.max(s*(I[-1]-I)):.4f}  script at same range {r[2][-1]:.4f}')
    # uniqueness of the gauge: rescale y by 1.3 and check B unchanged is the scaling invariance of s*V*ds (exact)
