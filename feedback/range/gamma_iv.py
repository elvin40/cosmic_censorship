"""Interval version of Theorem 1: Gamma(x)*sqrt(X/x) < 1 for 0<x<=X=2^2. mpmath.iv, outward rounding."""
from mpmath import iv,mp
import math,time
iv.dps=17;n=160;m=40;X=2.0**2
def Iv(a,b=None): return iv.mpf(a) if b is None else iv.mpf([a,b])
def Sfun(e):
    """nodes rho_i=i/n and upper bounds S_i >= int_{rho_i}^1 theta^2/rho, |theta|<= min(rho/2,(e+1-rho^2)/(2rho)); on a cell use both monotone bounds"""
    S=[iv.mpf(0)]*(n+1)
    for i in range(n-1,-1,-1):
        a=iv.mpf(i)/n;b=iv.mpf(i+1)/n
        u=b/4                                     # theta^2/rho = rho/4 on the first branch
        v=(iv.mpf(e)+1-a*a)**2/(4*a**3) if i else iv.mpf(1e9)
        S[i]=S[i+1]+iv.mpf(min(u.b,v.b))/n
    return S
SS=[Sfun(k/m) for k in range(m+1)]
def aup(x,k):
    N=sum((iv.exp(-iv.mpf(x)*S_) for S_ in SS[k][:-1]),iv.mpf(0))/n    # S decreasing in rho: left value is a lower bound of the integrand
    return (1/N-1).b
def gam(x0,x1):
    """upper bound of Gamma on [x0,x1]; eta cells [j/m,(j+1)/m]"""
    A=[aup(x1,k) for k in range(m+1)];g=0
    for j in range(m):
        a=iv.mpf(A[j+1]);e0=iv.mpf(j)/m;e1=iv.mpf(j+1)/m
        g=max(g,((2-e0*3/2)*a+iv.mpf(x1)*e1**3/8*(1+a)).b,((2+e1*3/2)*a-iv.mpf(x0)*e0**3/8).b)   # eta>=0 ; eta=-|eta|
    return g
if __name__=='__main__':
    t=time.time();w=0;x1=X;r=1.01
    while x1>.05:
        x0=x1/r;g=gam(x0,x1);b=(iv.mpf(g)*iv.sqrt(iv.mpf(X)/iv.mpf(x0))).b;w=max(w,b)
        if x1==X: print('top cell',g,b)
        x1=x0
    # x<=x1 (small): a<=exp(x/12)-1, Gamma<=3.5a+x(1+a)/8 <= x*(3.5*1.01/12+1.01/8)
    print('sup over x in [%.3f,%.4f] of Gamma(x)sqrt(X/x) <= %.5f'%(x1,X,float(w)),' small x: <=',.4209*math.sqrt(X*x1),'time %.0f s'%(time.time()-t))
