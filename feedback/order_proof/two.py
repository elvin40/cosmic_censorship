"""Response D_h(f) of K to a second, independent massless field with data eps*f (order eps^2), exact derivative of the dn.py scheme.
kappa = s dK/ds = 2 D_h(h). resp() returns K and kk[pair] at all labels (y,v)."""
import numpy as np,numba as nb,dn
@nb.njit(cache=True,error_model='numpy')
def geo(v,h,K,i,N,r,phi,t,g,kd):
    lp=np.exp(-K[i]);ec=lp;r[i]=0;phi[i]=h[i];t[i]=0;g[i]=1;kd[i]=0;I=0.;L=0.;Q=0.;qp=0.;Tp=0.;R=0.;mm=0.;J=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;R+=dr;I+=dr*(h[j]+h[j-1])/2;r[j]=R;phi[j]=I/R;t[j]=h[j]-phi[j];q=t[j]**2/R;L+=dr*(q+qp)/2;g[j]=np.exp(L);J+=dr*(g[j]+g[j-1])/2
        T=t[j]**2*g[j];Q+=dr*(T+Tp)/2;kd[j]=ec*Q/R**2;mm=max(mm,1-J/R/g[j]);lp=l;qp=q;Tp=T
    return mm
@nb.njit(cache=True,error_model='numpy')
def lin(v,x,K,i,N,r,kd,t,out):  # linear field: theta_x and x_y
    lp=np.exp(-K[i]);I=0.;t[i]=0;out[i]=0
    for j in range(i+1,N):
        l=np.exp(-K[j]);I+=(v[j]-v[j-1])*(l+lp)/2*(x[j]+x[j-1])/2;t[j]=x[j]-I/r[j];out[j]=kd[j]*t[j];lp=l
@nb.njit(cache=True,error_model='numpy')
def per(v,h,a,K,k,i,N,r,phi,t,g,kd,e,kp,Fp): # first variation with source e (added theta^2)
    ec=np.exp(-K[i]);lp=ec;l1p=-k[i]*ec;r1=0.;I1=0.;L1=0.;Q=0.;Q1=0.;q1p=0.;qp=0.;Tp=0.;T1p=0.;kp[i]=0;Fp[i]=0
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);l1=-k[j]*l;dr=d*(l+lp)/2;dr1=d*(l1+l1p)/2;r1+=dr1;I1+=(dr1*(h[j]+h[j-1])+dr*(a[j]+a[j-1]))/2
        R=r[j];t1=a[j]-I1/R+phi[j]*r1/R;q=t[j]**2/R;s=2*t[j]*t1+e[j];q1=s/R-q*r1/R;L1+=(dr1*(q+qp)+dr*(q1+q1p))/2
        T=t[j]**2*g[j];T1=(s+t[j]**2*L1)*g[j];Q+=dr*(T+Tp)/2;Q1+=(dr1*(T+Tp)+dr*(T1+T1p))/2
        kp[j]=kd[j]*(-k[i]-2*r1/R)+ec*Q1/R**2;Fp[j]=kp[j]*t[j]+kd[j]*t1;lp=l;l1p=l1;qp=q;q1p=q1;Tp=T;T1p=T1
@nb.njit(cache=True,error_model='numpy',parallel=False)
def resp(v,h0,F,store=True,muth=.995):
    n=F.shape[0];N=len(v);m=n*(n+1)//2;h=h0.copy();K=np.zeros(N);X=F.copy();a=np.zeros((m,N));k=np.zeros((m,N))
    KK=np.zeros((N,N));kk=np.zeros((m,N,N)) if store else np.zeros((m,1,N))
    B1=np.zeros((5,N));B2=np.zeros((5,N));t1=np.zeros((n,N));x1=np.zeros((n,N));t2=np.zeros((n,N));x2=np.zeros((n,N));k1=np.zeros(N);f1=np.zeros(N);k2=np.zeros(N);f2=np.zeros(N);z=np.zeros(N)
    for i in range(N-1):
        d=v[i+1]-v[i]
        mu=geo(v,h,K,i,N,B1[0],B1[1],B1[2],B1[3],B1[4])
        if not mu<muth: return i+1,KK,kk
        for p in range(n): lin(v,X[p],K,i,N,B1[0],B1[4],t1[p],x1[p])
        hp=h+d*B1[4]*B1[2];Kp=K+d*B1[4]
        geo(v,hp,Kp,i+1,N,B2[0],B2[1],B2[2],B2[3],B2[4])
        for p in range(n): lin(v,X[p]+d*x1[p],Kp,i+1,N,B2[0],B2[4],t2[p],x2[p])
        c=0
        for p in range(n):
            for q in range(p,n):
                per(v,h,a[c],K,k[c],i,N,B1[0],B1[1],B1[2],B1[3],B1[4],t1[p]*t1[q],k1,f1)
                per(v,hp,a[c]+d*f1,Kp,k[c]+d*k1,i+1,N,B2[0],B2[1],B2[2],B2[3],B2[4],t2[p]*t2[q],k2,f2)
                for j in range(i+1,N): a[c,j]+=d*(f1[j]+f2[j])/2;k[c,j]+=d*(k1[j]+k2[j])/2
                c+=1
        for p in range(n):
            for j in range(i+1,N): X[p,j]+=d*(x1[p,j]+x2[p,j])/2
        for j in range(i+1,N): h[j]+=d*(B1[4,j]*B1[2,j]+B2[4,j]*B2[2,j])/2;K[j]+=d*(B1[4,j]+B2[4,j])/2;KK[i+1,j]=K[j]
        if store:
            for c in range(m):
                for j in range(i+1,N): kk[c,i+1,j]=k[c,j]
        else:
            for c in range(m): kk[c,0,i+1]=k[c,i+1]
    return 0,KK,kk
def mat(x,n):
    A=np.zeros((n,n));iu=np.triu_indices(n);A[iu]=x;return A+A.T-np.diag(np.diag(A))
def thr(v,h):
    lo,hi=0.,1/np.abs(h).max()
    while dn.run(v,hi*h)[0]==0: lo=hi;hi*=1.5
    for _ in range(60):
        m=(lo+hi)/2
        if dn.run(v,m*h)[0]==0: lo=m
        else: hi=m
    return lo
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
FAM={'one':lambda v:v*G(v,1.2,.35),'two':lambda v:G(v,1.,.3)-.7*G(v,2.,.25),'packet':lambda v:np.sin(6*v)*G(v,1.5,.6),'far':lambda v:G(v,.5,.12)+.9*G(v,2.5,.12),'core':lambda v:G(v,.4,.15)+.15*G(v,2.3,.4),'hf':lambda v:np.sin(25*v)*G(v,1.5,.5),'steps':lambda v:np.tanh(40*(v-1))*G(v,1.2,.5),'ker':lambda v:1.5*G(v,.1,.05)+(1-2*v)*np.exp(-(v/2.2)**8),'lin':lambda v:v,'sq':lambda v:v*v}
