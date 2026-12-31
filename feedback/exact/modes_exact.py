"""Exact perturbations inside the class S -> S + delta (constant) and S -> S + delta*x, S + delta*Re zeta^n: weights and invariants."""
import sympy as sp
from lib import *
from special import metric,X
r,x,y,s=X; e,c,d,m=sp.symbols('e c d m',positive=True); Q=sp.Rational
S=e*(x**2+y**2)+c*(x**2-y**2)
sc={r:m**2*r,x:m*x,y:m*y,s:m**4*s}; J=sp.diag(m**2,m,m,m**4)
for n,pert in ((0,sp.Integer(1)),(1,x),(2,x*y),(3,x**3-3*x*y**2)):
    g=metric(S+d*pert,e); g2=(J*g.subs(sc,simultaneous=True)*J/m**6); tgt=metric(S+d*m**(n-2)*pert,e)
    print('n',n,'scaling maps delta -> delta*mu^(n-2):',(g2-tgt).applyfunc(sp.simplify)==sp.zeros(4,4),' rate per -log s: (2-n)/3 =',Q(2-n,3))
gg=metric((S+d).subs({e:Q(1,2),c:Q(1,5),d:Q(1,10)}),Q(1,2))
g0,gi,Rm=riemann_at(gg,X,{r:sp.Integer(0),x:sp.Integer(0),y:sp.Integer(0),s:sp.Integer(0)})
print('delta=1/10 at the former vertex r=x=y=0: Ric=0',ricci(gi,Rm)==sp.zeros(4,4),'Kretschmann',kretsch(gi,Rm),'det',g0.det())
