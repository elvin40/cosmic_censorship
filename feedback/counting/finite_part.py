"""Smooth self-similar interiors: sign of gam'(lam=0)=FP int_0^inf P dxi/G_inf^2, P=e^{2xi}G^2 (Hadamard finite part), against the count of rates in (0,inf).
P=C p^{-1/q} a(p), a analytic; d xi=-dp/(2 q p (1+p Q(w(p))))."""
import numpy as np
from css_count import *
def analytic(K,M=30):                                  # w(p) analytic curve, REVIEW recursion
    kap=K/(1-K);a=1/K;A=np.zeros(M);A[0]=1; c=lambda x,y,n:sum(x[i]*y[n-i] for i in range(n+1))
    for n in range(1,M):
        w2=[c(A,A,i) for i in range(n)]; Gq=[(1 if i==0 else 0)+2*A[i]+a*w2[i] for i in range(n)]
        rhs=sum(A[i]*(a*w2[n-1-i]) for i in range(n))+2*w2[n-1]-A[n-1]; A[n]=(rhs+sum(i*A[i]*Gq[n-1-i] for i in range(1,n)))/(kap-n)
    return A
def fp(K,p0):
    q=1-K; f=lambda l,y:(lambda p,w:[-1-p*(1+2*w+w*w/K),K/q*(1-w)+p*w*(w*w/K+2*w-1),p,np.exp(l/q+2*y[2])*((w*(1+2*q*p)-K)/(w+K))**2/(2*q)])(np.exp(y[0]),y[1])
    x=1e-4;l0=-np.log(1-x); ev=lambda l,y:y[0]-np.log(p0); ev.terminal=True
    s=solve_ivp(f,[l0,60],[np.log(1/x-(2-K)/(2*q)),K/q*x/2+K*(4-3*K)/(12*q*q)*x*x,np.log(x),0],rtol=1e-12,atol=1e-14,method='DOP853',events=ev); lp,w,lR,I=s.y[:,-1]; l=s.t[-1]
    A=analytic(K); M=len(A); P1=np.arange(M); wv=np.polyval(A[::-1],p0); mul=lambda a,b:np.convolve(a,b)[:M]
    def inv(a):
        b=np.zeros(M);b[0]=1/a[0]
        for n in range(1,M): b[n]=-np.dot(a[1:n+1],b[n-1::-1][:n])/a[0]
        return b
    def expi(c):                                        # exp(int_0^p c)
        g=np.r_[0,c[:-1]/P1[1:]];e=np.zeros(M);e[0]=1
        for n in range(1,M): e[n]=sum(j*g[j]*e[n-j] for j in range(1,n+1))/n
        return e
    up=lambda a:np.r_[0,a[:-1]]; Q=2*A+mul(A,A)/K;Q[0]+=1; one=np.eye(M)[0]; iD=inv(one+up(Q))        # dl=-dp iD/p
    # l + log p: d(l+log p)/dp=(1-iD)/p
    E=expi(np.r_[((one-iD)[1:]),0]/q); lR_=expi(-iD); S=A+2*q*up(A)-K*one; h=mul(S,inv(A+K*one)); a=mul(E,mul(mul(lR_,lR_),mul(h,h)))
    b=mul(a,iD); pn=p0**P1; Pp0=2*q*f(l,[lp,w,lR,I])[3]; C0=Pp0*p0**(1/q)/(a@pn)
    tail=C0/(2*q)*(b*pn*p0**(-1/q)/(P1-1/q)).sum()     # FP int_0^{p0} p^{-1/q-1} b dp /(2q)
    return I+tail,wv-w,C0
if __name__=='__main__':
    import json; Z=json.load(open('smooth_zeros.json')); known=range(8); zs=[float(Z[str(n)]) for n in known]      # written by smooth_seq.py
    for K,n in zip(zs,known):
        q=1-K; print('K %.10f 1/q %.4f poles of gam in 0<lam<1: %d | FP'%(K,1/q,int(np.ceil(1/q))-1),[('%.6e'%fp(K,p0)[0]) for p0 in (.03,.015,.0075)],'curve mismatch %.0e'%fp(K,.015)[1],'known number of rates in (0,inf) except translation:',n,flush=True)
