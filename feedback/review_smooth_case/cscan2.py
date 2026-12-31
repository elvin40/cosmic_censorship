"""Own computation of the amplitude C of p^kappa in w(p)=analytic(p)+C p^kappa at the cone (system of FEEDBACK 3.2.1, checked in sym.py). Multiprecision Taylor steps."""
import mpmath as mp, sys
from multiprocessing import Pool
mp.mp.dps=50
def series_step(w0,p0,K,h,M=40):          # Taylor of w'=kap(1-w)+p w(a w^2+2w-1), p'=-p-p^2(1+2w+a w^2)
    kap=K/(1-K);a=1/K; w=[w0];p=[p0]; w2=[];pw=[];pw2=[];pw3=[];pp=[]
    c=lambda x,y,n:mp.fsum(x[i]*y[n-i] for i in range(n+1))
    for n in range(M):
        w2.append(c(w,w,n)); pw.append(c(p,w,n)); pw2.append(c(pw,w,n)); pw3.append(c(pw2,w,n)); pp.append(c(p,p,n))
        dw=kap*((1 if n==0 else 0)-w[n])+a*pw3[n]+2*pw2[n]-pw[n]; dp=-p[n]-pp[n]-2*c(p,pw,n)-a*c(p,pw2,n)
        w.append(dw/(n+1)); p.append(dp/(n+1))
    return mp.polyval(w[::-1],h),mp.polyval(p[::-1],h),w,p
def center(K,x,M=60):                    # x=1-t; P=x p analytic; fit by recursion in x with t d/dt=-(1-x)d/dx ; prime=(1-x)d/dx
    kap=K/(1-K);a=1/K; w=[mp.mpf(0)];P=[mp.mpf(1)]; c=lambda x,y,n:mp.fsum(x[i]*y[n-i] for i in range(n+1))
    # (1-x) x w_x = kap(1-w)x + P w(a w^2+2w-1);  (1-x)(x P_x - P) = -xP - P^2(1+2w+a w^2)
    for n in range(1,M):
        def res(wn,Pn):
            W=w+[wn];Q=P+[Pn]; Pw=[c(Q,W,i) for i in range(n+1)];Pw2=[c(Pw,W,i) for i in range(n+1)]
            Pw3=c(Pw2,W,n); PP=c(Q,Q,n)
            e1=n*W[n]-(n-1)*W[n-1]-kap*((1 if n==1 else 0)-W[n-1])-a*Pw3-2*Pw2[n]+Pw[n]
            e2=(n-1)*Q[n]-(n-2)*Q[n-1]+Q[n-1]+PP+2*c(Q,Pw,n)+a*c(Q,Pw2,n)
            return e1,e2
        z=mp.mpf(0);o=mp.mpf(1); r0=res(z,z);r1=res(o,z);r2=res(z,o)  # linear in the new coefficients
        A=mp.matrix([[r1[0]-r0[0],r2[0]-r0[0]],[r1[1]-r0[1],r2[1]-r0[1]]]); s=mp.lu_solve(A,mp.matrix([-r0[0],-r0[1]])); w.append(s[0]);P.append(s[1])
    return mp.polyval(w[::-1],x),mp.polyval(P[::-1],x)/x
def C(K,p0=mp.mpf('0.01'),M=30):
    K=mp.mpf(K);kap=K/(1-K);a=1/K; w,p=center(K,mp.mpf('0.02')); 
    while p>p0:
        h=min(mp.mpf('0.05'),mp.mpf('0.3')/(1+p)); w1,p1,_,_=series_step(w,p,K,h)
        if p1<p0:
            lo,hi=mp.mpf(0),h
            _,_,cw,cp=series_step(w,p,K,h); hh=mp.findroot(lambda t:mp.polyval(cp[::-1],t)-p0,(lo,hi),solver='anderson',tol=1e-60); w,p=mp.polyval(cw[::-1],hh),p0; break
        w,p=w1,p1
        if abs(w)>1e6: return None
    A=[mp.mpf(1)]; c=lambda x,y,n:mp.fsum(x[i]*y[n-i] for i in range(n+1))   # analytic curve: w_p*(-p-p^2 G)=kap(1-w)+p w(a w^2+2w-1)
    for n in range(1,M):
        A.append(mp.mpf(0)); w2=[c(A,A,i) for i in range(n)]; G=[(1 if i==0 else 0)+2*A[i]+a*w2[i] for i in range(n)]
        rhs=mp.fsum(A[i]*(a*w2[n-1-i]) for i in range(n))+2*w2[n-1]-A[n-1]; conv=mp.fsum(i*A[i]*G[n-1-i] for i in range(1,n))
        A[n]=(rhs+conv)/(kap-n)             # -n A - conv = -kap A + rhs
    return (w-mp.polyval(A[::-1],p0))/p0**kap
def job(K): 
    r=C(K); r2=C(K,mp.mpf('0.004')); return K,r,r2
if __name__=='__main__':
    ks=[round(.34+.02*i,3) for i in range(8)]+[.505+.01*i for i in range(37)]
    with Pool(9) as P:
        for K,r,r2 in P.imap(job,ks): print('%.4f kappa %.4f C %s %s'%(K,K/(1-K),mp.nstr(r,8) if r is not None else r,mp.nstr(r2,8) if r2 is not None else r2),flush=True)
