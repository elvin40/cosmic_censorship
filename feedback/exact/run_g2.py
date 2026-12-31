"""Verification of G2 homothetic families: one-soliton at the vertex; polarized family; Kasner; rotation inversions."""
import sympy as sp
from lib import *
import soliton_metric as SM
Q=sp.Rational; o='metrics_verified.txt'
if 'sol' in __import__('sys').argv:
    t,Y,y,z=SM.X
    for d in (1,3,5,2):
        p=Q(d*d-2,2); w=p/2+1  # weight of t is 1/w
        g=SM.metric(d,1,2,p,2,-1); K=[t/w,0,y*(1-Q(1+d,2)/w),z*(1-Q(1-d,2)/w)]
        pts=[(Q(9,4),Q(1,4),0,0),(1,Q(1,9),0,0)]
        report(f'one-soliton at the vertex, seed d={d}, m=(1,2)',g,SM.X,K,pts,o)
# general Kasner circle with rational u
T,a,b,c=X=sp.symbols('T a b c',positive=True)
for u in (1,2,3,Q(3,2)):
    q=1+u+u*u; u=Q(u); q=1+u+u*u; P=[-u/q,(1+u)/q,u*(1+u)/q]; n=sp.lcm([v.q for v in P])  # T=tau^n
    g=sp.diag(-(n*T**(n-1))**2,*[T**(2*n*v) for v in P]); K=[T/n]+[(1-v)*x for v,x in zip(P,(a,b,c))]
    report(f'Kasner u={u} p={P}, t=T^{n}',g,X,K,[(Q(3,2),0,0,0)],o)
# inversion with respect to the rotation: Kasner (-1,2,2)/3, X=d_phi, lambda=rho^2 t^{4/3}, t=T^3
T,x,r,f=X=sp.symbols('T x r f',positive=True)
L=r**2*T**4; g=sp.diag(-9*T**4*L**2,T**(-2)*L**2,T**4*L**2,1/L)   # weight of new metric: T:1 -> 6+4+4... 
K=[T/9,4*x/9,r/9,4*f/3]
report('Kasner inverted with respect to the rotation',g,X,K,[(Q(3,2),0,Q(1,2),0)],o)
# Levi-Civita/Taub plane static and triple-root C metric
xx,yy,s,f=X=sp.symbols('xx yy s f',positive=True)
g=sp.diag(1/xx**3,1/yy**3,-yy**3,xx**3)/(xx+yy)**2
report('C-metric with triple roots',g,X,[-2*xx/3*1,-2*yy/3*1,s*Q(4,3)*1,f*Q(4,3)*1],[(Q(1,2),Q(2,3),0,0)],o)
