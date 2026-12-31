"""Does the coefficient loop of cert.center reach the exact Taylor coefficients of (w, Y=1/P) at xi=0?
Same recursion in exact rationals; n passes. Reference: 60 passes (stationary)."""
from fractions import Fraction as F
def mul(a,b,n):
    r=[F(0)]*n
    for i,x in enumerate(a[:n]):
        for j,y in enumerate(b[:n-i]): r[i+j]+=x*y
    return r
def inv(a,n):
    r=[1/a[0]]
    for k in range(1,n): r.append(-sum(a[j]*r[k-j] for j in range(1,k+1))/a[0])
    return r
def it(K,N,passes):
    q=1-K; w=[F(0)]*(N+1); Y=[F(0),F(1)]+[F(0)]*(N-1)
    for _ in range(passes):
        om,et=w[1:],Y[1:]; w2=mul(w,w,N+1); u=[w2[k]/K+2*w[k]+et[k]-(k==0) for k in range(N)]
        f=mul(mul(om,u,N),inv(et,N),N); f=[f[k]+2*K*((k==0)-w[k]) for k in range(N)]
        Y=[F(0)]+[(2*q*Y[k]+(k==0)+2*w[k]+w2[k]/K)/(k+1) for k in range(N)]; w=[F(0)]+[f[k]/(k+2) for k in range(N)]
    return w,Y
if __name__=='__main__':
    N=9
    for K in (F(11,20),F(7,10),F(19,20)):
        a,b=it(K,N,N+2); A,B=it(K,N,60); assert it(K,N,61)==(A,B)
        print('K',float(K),'first wrong order w,Y:',next((k for k in range(N+1) if a[k]!=A[k]),None),next((k for k in range(N+1) if b[k]!=B[k]),None))
        d=F(1,16); print('   error of the polynomial at xi=1/16: w %.2e  Y %.2e'%(float(sum((a[k]-A[k])*d**k for k in range(N+1))),float(sum((b[k]-B[k])*d**k for k in range(N+1)))))
        print('   passes needed:',next(n for n in range(1,60) if it(K,N,n)==(A,B)))
