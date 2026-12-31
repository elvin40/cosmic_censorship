import sympy as sp
from lib import *
from special import metric,X
r,x,y,s=X; e,c=sp.symbols('e c',real=True); Q=sp.Rational
S=e*(x**2+y**2)+c*(x**2-y**2); K=[2*r/3,x/3,y/3,Q(4,3)*s]
print('symbolic eps,c: L_K g=2g',lie(metric(S,e),X,K)==sp.zeros(4,4))
import os
open('metrics_verified.txt','w').write('Verified metrics (exact rational arithmetic at rational points)\n\n')
for ee,cc in [(0,0),(Q(1,2),0),(Q(1,2),Q(1,5)),(0,Q(1,5)),(2,1)]:
    sub={e:ee,c:cc}
    report(f'special family eps={ee} c={cc}',metric(S.subs(sub),ee),X,K,[(1,0,0,0),(Q(1,2),Q(1,3),Q(2,5),1),(Q(-1,2),Q(3,2),Q(2,5),1)],'metrics_verified.txt')
