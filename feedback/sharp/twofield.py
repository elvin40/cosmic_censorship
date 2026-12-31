"""Spherical model with two massless fields (theta^2 -> theta1^2+theta2^2), scheme of gap.dn. Tests: (0) reduction to one field; (1) convexity of the dispersing set: threshold factor of midpoints of critical data (>=1 needed);
(2) one change of outcome along s*(h1,h2); (3) one field: two data with the same theta^2 on the first cone and different sign pattern: thresholds."""
import sys;from gap import *
@nb.njit(error_model='numpy')
def rhs2(v,h,K,i,N,kd,F):
    lam=np.exp(-K[i]);r=L=J=Q=0.;I=np.zeros(2);tp=qp=0.;gp=1.;lp=lam;ec=lam;mm=0.;kd[i]=0.;F[:,i]=0.;t=np.zeros(2)
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;r+=dr;T=0.
        for a in range(2): I[a]+=dr*(h[a,j]+h[a,j-1])/2;t[a]=h[a,j]-I[a]/r;T+=t[a]**2
        q=T/r;L+=dr*(q+qp)/2;g=np.exp(L);J+=dr*(g+gp)/2;Q+=dr*(T*g+tp*gp)/2;kd[j]=ec*Q/(r*r)
        for a in range(2): F[a,j]=kd[j]*t[a]
        m=1-J/r/g
        if not m<=mm: mm=m
        lp=l;tp=T;qp=q;gp=g
    return mm
@nb.njit(error_model='numpy')
def run2(v,h0):
    N=len(v);h=h0.copy();K=np.zeros(N);k1=np.zeros(N);k2=np.zeros(N);f1=np.zeros((2,N));f2=np.zeros((2,N))
    for i in range(N-1):
        m=rhs2(v,h,K,i,N,k1,f1)
        if not m<.995: return 1
        d=v[i+1]-v[i];m=rhs2(v,h+d*f1,K+d*k1,i+1,N,k2,f2)
        if not np.isfinite(m): return 1
        for j in range(i+1,N):
            K[j]+=d*(k1[j]+k2[j])/2
            for a in range(2): h[a,j]+=d*(f1[a,j]+f2[a,j])/2
    return 0
def th(v,h,tol=1e-7):
    x=.02/np.abs(h).max()
    while run2(v,x*h)==0:x*=1.1
    lo,hi=x/1.1,x
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if run2(v,m*h)==0: lo=m
        else: hi=m
    return lo
def job(a):
    sd,N=a;g=np.random.default_rng(sd);v=np.linspace(0,4,N+1);R=lambda:convex.rnd(g,v+1e-300);Z=np.zeros(N+1)
    X=np.array([R(),Z]) if sd%3==0 else np.array([R(),R()*g.choice([.3,1,2])]);Y=np.array([Z,R()]) if sd%3==0 else np.array([R(),R()])
    X=X*th(v,X);Y=Y*th(v,Y);f=min(th(v,(1-t)*X+t*Y) for t in (.25,.5,.75));W=X+Y;s=th(v,W);o=[run2(v,W*s*x) for x in np.r_[np.linspace(.1,.99,12),np.linspace(1.001,3,25)]];return sd,N,f,int(np.abs(np.diff(o)).sum())
if __name__=='__main__':
    v=np.linspace(0,3,401);h=EL.L()['control'][1](v+1e-300);print('reduction: one field',EL.thr(v,h),'two equal fields*sqrt2',th(v,np.array([h,h]))*2**.5,flush=True)
    G=lambda c,w,s:(lambda r:s*(r/c)**2*np.exp(-((r-c)/w)**2))     # theta given; h=theta+phi, phi=int theta/r
    for N in (400,800):
        v=np.linspace(0,4,N+1);o=[]
        for s in (1,-1):
            t=G(1.,.25,1)(v)+.8*G(2.,.3,s)(v);p=np.r_[0,np.cumsum((lambda q:(q[1:]+q[:-1])/2)(np.r_[0,t[1:]/v[1:]])*np.diff(v))];o.append(EL.thr(v,t+p))
        print('same theta^2, relative sign +,-: thresholds',N,o,flush=True)
    with get_context('fork').Pool(6) as P:
        for N in map(int,sys.argv[1:] or (300,600)): 
            A=np.array(P.map(job,[(k,N) for k in range(60)]));i=A[:,2].argmin();print('N',N,'pairs',len(A),'smallest mixture threshold factor %.6f seed %d'%(A[i,2],A[i,0]),'lines with more than one change',(A[:,3]>1).sum(),flush=True)
