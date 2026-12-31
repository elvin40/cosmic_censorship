"""Table of Section 4 and the statements w(k), D dimensions; t^{-1}d_t in wave gauge for rational u; identity g^{-1}(dw,dw) on F."""
from fractions import Fraction as Q
import sympy as sp
def row(n,p,D):
    c=[1-q for q in p]; assert sum(p)==1; d=Q(D-2,2); kb=max(p); alg=max(c[k]-c[i]-c[j] for k in range(len(p)) for i in range(len(p)) for j in range(len(p)) if len({i,j,k})==3)
    print(n,'sum p^2 =',sum(q*q for q in p),'kappa',kb,'w(1)',d-Q(1,2)*(1-kb),'zero at',Q(1,2)+d/(1-kb),'largest algebra rate',alg,'visible k>',Q(1,2)+(d-alg)/(1-kb))
row('u=1',[Q(-1,3),Q(2,3),Q(2,3)],4); row('u=2',[Q(-2,7),Q(3,7),Q(6,7)],4); row('(7,1,1)/9',[Q(7,9),Q(1,9),Q(1,9)],4)
row('D=5',[Q(-1,2)]+[Q(1,2)]*3,5); row('D=50',[Q(-1,7)]*21+[Q(1,7)]*28,50)
for u in (1,2,Q(3,2)):
    D=1+u+u*u; print('u',u,'rates (2u-b u^2-c)/D > 0:',sorted({((b,c),str((2*u-b*u*u-c)/D)) for b in range(4) for c in range(6) if 2*u-b*u*u-c>0}))
t=sp.symbols('t',positive=True)   # Box(f d_t)^t = -(f''+f'/t-f*sum p_i^2/t^2): f=1/t
print('f=1/t:',sp.simplify(sp.diff(1/t,t,2)+sp.diff(1/t,t)/t-(1/t)/t**2),'(any Kasner, sum p_i=sum p_i^2=1)')
