"""exact check of the formula for q'(0) (qprime.py) against the exact engine, and S(y)=2<c2>-<c1>^2 for the lapse ratio c(y,1)"""
import sys;sys.path[:0]=['../monotone','../posrep']
from dimser import *
def cser(p0,D,n=2):
    K,p,lam,eta,e=dcoeffs(p0,n,D,True);N=n+1;rho=[L(z,0) for z in lam];nu,c=nuc(K,rho,lam,expo(K,N),p,N,eta);return c
def S(p0,D,ys,n=2):      # c0=1; T_n=int_0^y c_n(y',1)dy' ; label v fixed=1: X=1-Y
    c=cser(p0,D,n);one=[z.compose(Y,1-Y) for z in c];T=[inty(z) for z in one]
    return [(y,*[E(z,y,0)/y for z in T]) for y in ys]
def closed(co,D):         # q'(0), p=sum co v^k on [0,1]
    D=fmpq(D);eta=D-3;e=(D-2)/2;from collections import defaultdict
    P=dict(enumerate(co));mul=lambda a,b:(lambda o:[o.__setitem__(i+j,o[i+j]+x*y) for i,x in a.items() for j,y in b.items()] and o)(defaultdict(lambda:fmpq(0)))
    p2=mul(P,P);En={k+2:x/(k+2) for k,x in p2.items()};nu={k:x*eta/(eta+k) for k,x in En.items()};q=mul(nu,P);f={k:x*e/(e+k) for k,x in q.items()}
    I=lambda a:sum((x/(k+1) for k,x in a.items()),fmpq(0));return eta*I(mul(En,p2))-(eta+1)*I(mul(P,f))
if __name__=='__main__':
    from flint import fmpq as f
    for D in (4,7,f(9,2)):
        co=[f(3),f(-7),f(5,2)];p0=sum((q*(Y+X)**k for k,q in enumerate(co)),Z);c=cser(p0,D);c1,c2=[z.compose(Y,1-Y) for z in c[1:]]
        q=dv(c2-c1*c1/2);q=(c2-c1*c1/2).derivative(0);print(D,E(q,0,0),closed(co,D))
