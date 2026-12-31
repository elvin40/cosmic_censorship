"""Gamma(X)=max over eta in [-1,1] of [(2-1.5 eta)a + X eta^3 (1+a)/8] ; extremal |theta| (units P=r=1): rho|theta| = min(rho^2/2, |eta|/2+(1-rho^2)/2), a = 1/N-1, N=int exp(-X int_rho^1 theta^2/r) d rho.
Upper value: rectangle sums with the larger integrand value on each cell (theta^2/r is unimodal: value at both ends, plus the kink node)."""
import numpy as np
def a_of(X,e,n=2000):
    k=np.sqrt((1+e)/2);x=np.unique(np.r_[np.linspace(0,1,n+1),k]);th=np.minimum(x**2/2,e/2+(1-x**2)/2)/np.maximum(x,1e-300);th[0]=0
    f=np.maximum(th[1:]**2/x[1:],np.r_[0,th[1:-1]**2/x[1:-1]]);S=np.r_[np.cumsum((f*np.diff(x))[::-1])[::-1],0]   # S(rho) upper, decreasing in rho
    return 1/np.sum(np.exp(-X*S[:-1])*np.diff(x))-1                                                           # lower sum for N
def Gam(X,m=201):
    E=np.linspace(-1,1,m);A=np.array([a_of(X,abs(e)) for e in E]);
    lo=np.minimum(E[:-1],0);v=[]
    for i in range(m-1):                                      # upper bound on the cell [E_i,E_i+1]
        a=max(A[i],A[i+1]);v.append((2-1.5*E[i])*a+X*E[i+1]**3/8*(1+(a if E[i+1]>0 else min(A[i],A[i+1]))))
    v=np.array(v);i=v.argmax();return v[i],E[i]
if __name__=='__main__':
    for q in (.85,1,1.5,1.7,1.8,1.9,1.95,2,2.05,2.1,2.15,2.2,2.3): print(q,Gam(q*q))
    q=np.linspace(.05,2.2,87);g=np.array([Gam(x*x)[0] for x in q]);print('Gamma/q increasing:',np.all(np.diff(g/q)>0))
