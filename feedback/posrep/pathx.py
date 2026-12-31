"""Exact: c2 - int_0^y b_2(u,v)du (feedback part of the first moment), v^8 at (1/2,1); refinement of path m2 for v^8 at y=.05 and .02."""
from path import *
h=(Y+X)**8;th=h-M(h);L=mulx(M(divx(th*th)));b2=divx(L*L-M(L*L))/2;N=inty(b2);c=coeffs(h,3)
for y in (fmpq(1,2),fmpq(1,4)): e=ev([c[1]-N],y,1)[0];print('v^8 y',y,'c2 - naive exact sign',e>0,'relative',int(e.p)/int(e.q)/(int(ev(c,y,1)[1].p)/int(ev(c,y,1)[1].q)))
f=lambda q:int(q.p)/int(q.q)
for y in (fmpq(1,50),fmpq(1,20),fmpq(1,10)):
    m2=2*f(ev(c,y,1)[2])
    for nt in (1200,4800,19200): o,n=test(h,f(y),1.,40,nt);print('y',y,'nt',nt,'path m2/exact %.6f'%(o[5]/m2),'neg mass %.4f'%n)
