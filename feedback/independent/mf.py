"""Second-order response D_H(f) of K(y,v) to an added independent massless field f on a base with F fields H (F,N). Same scheme as order_proof/two.py (labels, Heun), several base fields.
Optionally the target has curvature kc: base field 0 runs along a geodesic (F must be 1), the added field is the normal coordinate n (metric dn^2+f(n)^2 dx^2, f=1-kc n^2/2).
D = coefficient of eps^2 of K when f*eps is added. resp returns K, response matrices at the chosen labels."""
import numpy as np,numba as nb
O=dict(cache=True,error_model='numpy')
@nb.njit(**O)
def geo(v,H,K,i,N,r,ph,t,g,kd):
    F=H.shape[0];lp=np.exp(-K[i]);ec=lp;r[i]=0.;g[i]=1.;kd[i]=0.;R=0.;L=0.;Q=0.;qp=0.;Tp=0.;J=0.;mm=0.
    I=np.zeros(F)
    for a in range(F): ph[a,i]=H[a,i];t[a,i]=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;R+=dr;r[j]=R;s=0.
        for a in range(F):
            I[a]+=dr*(H[a,j]+H[a,j-1])/2;ph[a,j]=I[a]/R;t[a,j]=H[a,j]-ph[a,j];s+=t[a,j]**2
        q=s/R;L+=dr*(q+qp)/2;g[j]=np.exp(L);J+=dr*(g[j]+g[j-1])/2;T=s*g[j];Q+=dr*(T+Tp)/2;kd[j]=ec*Q/R**2;m=1-J/R/g[j]
        if not m<=mm: mm=m
        lp=l;qp=q;Tp=T
    return mm
@nb.njit(**O)
def bg(v,H0,muth=.995):
    F,N=H0.shape;H=H0.copy();K=np.zeros(N);r=np.zeros(N);ph=np.zeros((F,N));t1=np.zeros((F,N));t2=np.zeros((F,N));g=np.zeros(N);k1=np.zeros(N);k2=np.zeros(N)
    for i in range(N-1):
        if not geo(v,H,K,i,N,r,ph,t1,g,k1)<muth: return i+1
        d=v[i+1]-v[i];Hp=H.copy();Kp=K.copy()
        for j in range(i+1,N):
            Kp[j]+=d*k1[j]
            for a in range(F): Hp[a,j]+=d*k1[j]*t1[a,j]
        if not geo(v,Hp,Kp,i+1,N,r,ph,t2,g,k2)<muth: return i+1
        for j in range(i+1,N):
            K[j]+=d*(k1[j]+k2[j])/2
            for a in range(F): H[a,j]+=d*(k1[j]*t1[a,j]+k2[j]*t2[a,j])/2
    return 0
def thr(v,H,it=30):
    lo,hi=0.,1/np.abs(H).max()
    while bg(v,hi*H)==0: lo=hi;hi*=1.5
    for _ in range(it):
        m=(lo+hi)/2
        if bg(v,m*H)==0: lo=m
        else: hi=m
    return lo
@nb.njit(**O)
def lin(v,x,K,i,N,r,kd,t,out):
    lp=np.exp(-K[i]);I=0.;t[i]=0.;out[i]=0.
    for j in range(i+1,N):
        l=np.exp(-K[j]);I+=(v[j]-v[j-1])*(l+lp)/2*(x[j]+x[j-1])/2;t[j]=x[j]-I/r[j];out[j]=kd[j]*t[j];lp=l
@nb.njit(**O)
def per(v,H,A,K,k,i,N,r,ph,t,g,kd,e,kp,Fp):
    F=H.shape[0];ec=np.exp(-K[i]);lp=ec;l1p=-k[i]*ec;r1=0.;I1=np.zeros(F);L1=0.;Q=0.;Q1=0.;q1p=0.;qp=0.;Tp=0.;T1p=0.;kp[i]=0.;t1=np.zeros(F)
    for a in range(F): Fp[a,i]=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);l1=-k[j]*l;dr=d*(l+lp)/2;dr1=d*(l1+l1p)/2;r1+=dr1;R=r[j];s0=0.;s=e[j]
        for a in range(F):
            I1[a]+=(dr1*(H[a,j]+H[a,j-1])+dr*(A[a,j]+A[a,j-1]))/2;t1[a]=A[a,j]-I1[a]/R+ph[a,j]*r1/R;s0+=t[a,j]**2;s+=2*t[a,j]*t1[a]
        q=s0/R;q1=s/R-q*r1/R;L1+=(dr1*(q+qp)+dr*(q1+q1p))/2;T=s0*g[j];T1=(s+s0*L1)*g[j];Q+=dr*(T+Tp)/2;Q1+=(dr1*(T+Tp)+dr*(T1+T1p))/2
        kp[j]=kd[j]*(-k[i]-2*r1/R)+ec*Q1/R**2
        for a in range(F): Fp[a,j]=kp[j]*t[a,j]+kd[j]*t1[a]
        lp=l;l1p=l1;qp=q;q1p=q1;Tp=T;T1p=T1
@nb.njit(**O)
def resp(v,H0,X0,li,lj,ext=np.zeros((0,0,0)),muth=.9999):
    """labels (li,lj). ext: optional prescribed sources (n,N,N) of theta^2 (then X0 is ignored, n responses, no pairs)"""
    F,N=H0.shape;E=ext.shape[0];n=X0.shape[0];m=E if E else n*(n+1)//2;M=len(li)
    H=H0.copy();K=np.zeros(N);X=X0.copy();A=np.zeros((m,F,N));k=np.zeros((m,N));KK=np.zeros(M);kk=np.zeros((m,M))
    r1=np.zeros(N);p1=np.zeros((F,N));t1=np.zeros((F,N));g1=np.zeros(N);c1=np.zeros(N);r2=np.zeros(N);p2=np.zeros((F,N));t2=np.zeros((F,N));g2=np.zeros(N);c2=np.zeros(N)
    s1=np.zeros((n,N));x1=np.zeros((n,N));s2=np.zeros((n,N));x2=np.zeros((n,N));q1=np.zeros(N);q2=np.zeros(N);f1=np.zeros((F,N));f2=np.zeros((F,N));Ha=np.zeros((F,N));Aa=np.zeros((F,N));Ka=np.zeros(N);ka=np.zeros(N);Xa=np.zeros(N)
    for i in range(N-1):
        d=v[i+1]-v[i]
        if not geo(v,H,K,i,N,r1,p1,t1,g1,c1)<muth: return i+1,KK,kk
        for j in range(i,N):
            Ka[j]=K[j]+d*c1[j]
            for a in range(F): Ha[a,j]=H[a,j]+d*c1[j]*t1[a,j]
        if not geo(v,Ha,Ka,i+1,N,r2,p2,t2,g2,c2)<muth: return i+1,KK,kk
        if not E:
            for p in range(n):
                lin(v,X[p],K,i,N,r1,c1,s1[p],x1[p])
                for j in range(i,N): Xa[j]=X[p,j]+d*x1[p,j]
                lin(v,Xa,Ka,i+1,N,r2,c2,s2[p],x2[p])
        c=0
        for p in range(m if E else n):
            for q in range(p,p+1 if E else n):
                per(v,H,A[c],K,k[c],i,N,r1,p1,t1,g1,c1,ext[p,i] if E else s1[p]*s1[q],q1,f1)
                for j in range(i,N):
                    ka[j]=k[c,j]+d*q1[j]
                    for a in range(F): Aa[a,j]=A[c,a,j]+d*f1[a,j]
                per(v,Ha,Aa,Ka,ka,i+1,N,r2,p2,t2,g2,c2,ext[p,i+1] if E else s2[p]*s2[q],q2,f2)
                for j in range(i+1,N):
                    k[c,j]+=d*(q1[j]+q2[j])/2
                    for a in range(F): A[c,a,j]+=d*(f1[a,j]+f2[a,j])/2
                c+=1
        for j in range(i+1,N):
            K[j]+=d*(c1[j]+c2[j])/2
            for a in range(F): H[a,j]+=d*(c1[j]*t1[a,j]+c2[j]*t2[a,j])/2
            if not E:
                for p in range(n): X[p,j]+=d*(x1[p,j]+x2[p,j])/2
        for q in range(M):
            if li[q]==i+1:
                KK[q]=K[lj[q]]
                for c in range(m): kk[c,q]=k[c,lj[q]]
    return 0,KK,kk
def mats(kk,n):
    iu=np.triu_indices(n);M=kk.shape[1];A=np.zeros((M,n,n));A[:,iu[0],iu[1]]=kk.T;A[:,iu[1],iu[0]]=kk.T;return A
if __name__=='__main__':
    import sys,time;sys.path.insert(0,'../order_proof');import two
    N=161;v=np.linspace(0,2.5,N);h=two.FAM['two'](v);s=two.thr(v,h);H=.95*s*h[None];X=np.array([np.cos((c+1)*v) for c in range(6)])
    li=np.array([40,100,160]);lj=np.array([90,150,160]);a=two.resp(v,H[0],X,True);resp(v,H,X,li,lj);t=time.time();b=resp(v,H,X,li,lj);print('time',time.time()-t)
    for q in range(3): print(abs(a[1][li[q],lj[q]]-b[1][q]),np.abs(a[2][:,li[q],lj[q]]-b[2][:,q]).max()/np.abs(b[2][:,q]).max())
    c,S=.6,.8;d=resp(v,np.array([c*H[0],S*H[0]]),X,li,lj);print('rotation',np.abs(d[2]-b[2]).max(),'thr',s,thr(v,h[None]))
    # finite difference on two-field base
    G=np.array([H[0]*.6,.5*s*np.sin(3*v)]);z=resp(v,G,X[:1],li,lj)
    def Kof(e): return resp(v,np.vstack([G,e*X[0]]),X[:1]*0,li,lj)[1]
    e=.01;print('fd',(Kof(e)-Kof(0))/e**2/z[2][0],(Kof(e/2)-Kof(0))/(e/2)**2/z[2][0])
