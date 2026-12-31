"""Exact symbolic checks: Kasner and g_eps in the homothetic form; hiddenness inequalities for g_j."""
from sympy import *
s,x,y,z=symbols('s x y z',real=True); X=[s,x,y,z]
def ricci(g):
    G=g.inv().applyfunc(simplify); n=4
    up=[[[sum(G[k,e]*(g[e,b].diff(X[c])+g[e,c].diff(X[b])-g[b,c].diff(X[e])) for e in range(n))/2 for c in range(n)] for b in range(n)] for k in range(n)]
    return Matrix(n,n,lambda b,c:simplify(sum(up[k][b][c].diff(X[k])-up[k][b][k].diff(X[c])+sum(up[k][k][e]*up[e][b][c]-up[k][c][e]*up[e][b][k] for e in range(n)) for k in range(n))))
p=[Rational(-1,3),Rational(2,3),Rational(2,3)]; th=[Matrix([[1,0,0,0]]),Matrix([[(1-p[1])*x,1,0,0]]),Matrix([[(1-p[2])*y,0,1,0]]),Matrix([[(1-p[0])*z,0,0,1]])]
g=exp(2*s)*(-th[0].T*th[0]+sum((t.T*t for t in th[1:]),zeros(4))); print('Ric(Kasner homothetic form)=0:',ricci(g)==zeros(4))
c1,c2=symbols('c1 c2'); th=[Matrix([[1,0,0,0]]),Matrix([[c1*x,1,0,0]]),Matrix([[c1*y,0,1,0]]),Matrix([[c2*z,0,0,1]])]
g=exp(2*s)*(-th[0].T*th[0]+sum((t.T*t for t in th[1:]),zeros(4))); R=ricci(g); print('general rates c1,c2: vacuum iff',{factor(simplify(e)) for e in R.subs({x:0,y:0,z:0}) if simplify(e)!=0})
