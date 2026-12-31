"""Trace formula for prescribed time-periodic profiles (not solutions): sum_j [log|z_j|/H - lam0_j] against T1=3<a_C+int aB/x^2 dx>, lam0_j=2k-1-j(1-k), k=<a_C>. Label of the center, constants removed.
4th order Magnus steps in mpmath.  usage: trace_periodic_mp.py n dps steps"""
from trace_mp import *
def expm(M):
    n=len(M); nr=max(sum(abs(v) for v in r) for r in M); s=max(0,int(mp.ceil(mp.log(nr,2)))+3) if nr>0 else 0; M=M/mp.mpf(2)**s; R=T=np.array([[mp.mpf(i==j) for j in range(n)] for i in range(n)],dtype=object)
    for k in range(1,60):
        T=T@M/k; R=R+T
        if max(abs(v) for v in T.ravel())<mp.mpf(10)**(-mp.mp.dps): break
    for _ in range(s): R=R@R
    return R
def f1(x,c,s): return x*(1+mp.mpf('.6')*c(2))+mp.mpf('.4')*x*x*s(2)                 # period H
def f2(x,c,s): return mp.mpf('1.5')*x*c(1)+x*x*s(1)                                  # changes sign after H; theta has zeros
def f3(x,c,s): return mp.mpf('2.2')*x*c(1)-mp.mpf('2.5')*x*x*s(1)*(1-x/3)
def run(nm,H,n,N,ql=True):
    g=G(n); H=mp.mpf(H); g3=mp.sqrt(3)/6; M=g.E[1:,1:]; aC=[];Tr=[];neg=[]
    for i in range(N):
        J=[]
        for q in (mp.mpf(1)/2-g3,mp.mpf(1)/2+g3):
            t=(i+q)/N; c=lambda k:mp.cos(k*mp.pi*t); s=lambda k:mp.sin(k*mp.pi*t); h=globals()[nm](g.x,c,s); f,_,Jc,a,B,th,V=g.ops(h); assert min((B-g.x)[:-1])>0; J.append(Jc[1:,1:]-Jc[:1,1:]); r=a*B*g.xi**2; r[0]=(g.D@(g.D@a))[0]/2*B[0]; aC.append(a[-1]); Tr.append(3*(a[-1]+(g.I@r)[-1])); neg.append(min((th*th*(1+a)-a)[1:]))
        d=H/N; M=expm(d/2*(J[0]+J[1])+mp.sqrt(3)/12*d*d*(J[1]@J[0]-J[0]@J[1]))@M
    k=sum(aC)/len(aC); T=sum(Tr)/len(Tr); w=sorted(mp.eig(tolist(M),left=False,right=False),key=lambda z:-abs(z)); return w,k,T,H,min(neg)
if __name__=='__main__':
    n,dps,N=map(int,sys.argv[1:4]); mp.mp.dps=dps
    for nm,H in (('f1',1),('f2',1),('f2',3),('f3',2)):
        t0=time.time(); w1=run(nm,H,n-6,N//2)[0]; w,k,T,H,ng=run(nm,H,n,N); j=0;S=[];s=mp.mpf(0)
        while j<n-8 and min(abs(w[j]-v) for v in w1)<1e-3*abs(w[j]): s+=mp.log(abs(w[j]))/H-(2*k-1-j*(1-k)); S.append(s); j+=1
        print('%s H %s kappa %s min((1+a)theta^2-a) %s | T1 %s (%.0f s)\n  rates(sign) %s\n  partial sums %s'%(nm,mp.nstr(H,3),mp.nstr(k,6),mp.nstr(ng,4),mp.nstr(T,8),time.time()-t0,' '.join(mp.nstr(mp.log(abs(q))/H,5)+('c' if abs(mp.im(q))>1e-9*abs(q) else '+' if mp.re(q)>0 else '-') for q in w[:j]),' '.join(mp.nstr(q,6) for q in S)),flush=True)
