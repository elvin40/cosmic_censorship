"""Smooth self-similar exterior. rho=dlog r/dL, X=dphi/dL, L=log|z|, z=similarity coordinate outside C, q=1-k^2:
rho' = rho-rho^2-2k rho X-X^2,  X' = X/q-k rho/q-2 rho X.  Cone C: origin.  Regular outgoing cone: (1/q,-k/q).  Marginally trapped: rho=0, X!=0.
On the smooth curve w=k X/rho=1+sum b_j rho^j. mu/(1-mu) from gg. Arbitrary precision, Taylor steps."""
import sys, json
from mpmath import mp, mpf, sqrt
def series(K,N):                 # rho*w_rho*(1-rho*Nn)=kap*(w-1)+rho*w*M, Nn=1+2w+w^2/K, M=w^2/K+2w-1
    kap=K/(1-K); w=[mpf(1)]; w2=[mpf(1)]; w3=[mpf(1)]
    for j in range(1,N+1):
        i=j-1
        s=w3[i]/K+2*w2[i]-w[i]                                   # w*M at order j-1
        d=[m*w[m] for m in range(j)]                             # rho w_rho
        s+=sum(d[m]*((1 if i-m==0 else 0)+2*w[i-m]+w2[i-m]/K) for m in range(1,j))
        w.append(s/(j-kap))
        w2.append(sum(w[m]*w[j-m] for m in range(j+1))); w3.append(sum(w[m]*w2[j-m] for m in range(j+1)))
    return w
def step(r,x,k,q,h,N):
    R=[r];X=[x]
    for n in range(N):
        rr=sum(R[m]*R[n-m] for m in range(n+1)); rx=sum(R[m]*X[n-m] for m in range(n+1)); xx=sum(X[m]*X[n-m] for m in range(n+1))
        R.append((R[n]-rr-2*k*rx-xx)/(n+1)); X.append((X[n]/q-k*R[n]/q-2*rx)/(n+1))
    return mp.polyval(R[::-1],h),mp.polyval(X[::-1],h)
def run(K,rho0=mpf('0.02'),N=60,h=mpf('0.05'),NT=30,Lmax=80):
    k=sqrt(K);q=1-K;w=series(K,N); r=rho0; x=r*mp.polyval(w[::-1],r)/k
    err=abs(w[-1]*r**N); L=mpf(0); path=[(L,r,x)]; dmin=mpf(9)
    while r>0 and L<Lmax:
        r,x=step(r,x,k,q,h,NT); L+=h; path.append((L,r,x)); 
        dmin=min(dmin,abs(r-1/(2*(1+k)))+abs(x-1/(2*(1+k))))
    return path,err,dmin
if __name__=='__main__':
    mp.dps=60
    Z=json.load(open('../counting/smooth_zeros.json'))
    for n in range(15):
        K=mpf(Z[str(n)]) if n else mpf(1)/3
        p,e,d=run(K); print(n,'K %.8f kap %.5f'%(K,K/(1-K)),'series tail %.1e'%e,'end L %.2f rho %.4f X %.4f'%p[-1],'dist to S- %.3e'%d,'trapped' if p[-1][1]<=0 else 'NOT',flush=True)
    print('scan kappa')
    for i in range(2,70):
        kap=mpf(i)/8+mpf('0.0625')
        K=kap/(1+kap); p,e,d=run(K); print('kap %.4f X_end %.4f dist %.2e %s'%(kap,p[-1][2],d,'trapped' if p[-1][1]<=0 else 'NOT'),flush=True)
