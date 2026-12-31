"""Number of Killing fields of the two-parameter family: rank of (r, S, |grad S|^2) (r+iS is an invariant, from Psi2^2~(r+iS)^-6)."""
import sympy as sp
from special import metric,X
r,x,y,s=X; Q=sp.Rational
for e,c in ((Q(1,2),0),(Q(1,2),Q(1,5)),(0,Q(1,5)),(0,0)):
    S=e*(x*x+y*y)+c*(x*x-y*y); g=metric(S,e); gi=g.inv(); d=[sp.diff(S,v) for v in X]
    N=sp.together(sum(gi[i,j]*d[i]*d[j] for i in range(4) for j in range(4)))
    R=sp.together(gi[0,0])
    J=sp.Matrix([r,S,N,R]).jacobian([r,x,y]).subs({r:Q(3,4),x:Q(1,3),y:Q(2,5)}); print('eps',e,'c',c,'rank',J.rank(),'=> at most',4-J.rank(),'Killing fields acting with distinct orbits')
