"""Exact rational arithmetic. At kappa=n the analytic curve w=1+sum A_j p^j has the resonance obstruction R_n: (kappa-n)A_n=R_n. C(K) ~ -R_n/(kappa-n)+O(1).
Same sign of R_n and R_{n+1} => C changes sign on (n,n+1) => a smooth interior exists with kappa in (n,n+1)."""
from fractions import Fraction as F
import sys
def R(n):
    K=F(n,n+1);a=1/K;kap=F(n);A=[F(1)]; c=lambda x,y,m:sum(x[i]*y[m-i] for i in range(m+1)); w2=[]
    for j in range(1,n+1):
        w2.append(c(A,A,j-1)); Gq=[(1 if i==0 else 0)+2*A[i]+a*w2[i] for i in range(j)]
        rhs=sum(A[i]*(a*w2[j-1-i]) for i in range(j))+2*w2[j-1]-A[j-1]; X=rhs+sum(i*A[i]*Gq[j-1-i] for i in range(1,j))
        if j==n: return X
        A.append(X/(kap-j))
if __name__=='__main__':
    v=[R(n) for n in range(1,41)]; print('signs n=1..40:',''.join('+' if x>0 else '-' if x<0 else '0' for x in v)); print([float('%.4g'%float(x)) for x in v[:12]]); print('ratios',[round(float(v[i+1]/v[i]),3) for i in range(0,39,3)])
