"""Evolution with F independent massless fields. Same scheme as refcode/ref.py (double null, unknowns D=r_x-R0, X_a=(r phi_a)_x, k), no series.
run returns (last cone reached, trapped flag, K at arrival per cone, max constraint error, trapped (cone,ray,r))."""
import numpy as np,numba as nb
O=dict(cache=True,error_model='numpy')
@nb.njit(**O)
def cum(g,o,i,n,van):
    L=n-i;o[i]=0.
    if L>=4:
        o[i+1]=(9*g[i]+19*g[i+1]-5*g[i+2]+g[i+3])/24
        for j in range(i+1,n-2): o[j+1]=o[j]+(13*(g[j]+g[j+1])-g[j-1]-g[j+2])/24
        o[n-1]=o[n-2]+(9*g[n-1]+19*g[n-2]-5*g[n-3]+g[n-4])/24
    elif L==3:
        if van==2:
            a=(8*g[i+1]-g[i+2])/4;b=(g[i+2]-4*g[i+1])/4;o[i+1]=a/3+b/4;o[i+2]=8*a/3+4*b
        else: o[i+1]=(5*g[i]+8*g[i+1]-g[i+2])/12;o[i+2]=(g[i]+4*g[i+1]+g[i+2])/3
    elif L==2: o[i+1]=(g[i+1]/3 if van==2 else (g[i]+g[i+1])/2)
@nb.njit(**O)
def rhs(R0,D,X,k,i,n,dD,dX,dk,W):
    """W rows: 0 r_x,1 r,2 m,3 r_u,4 sum z^2,5.. work"""
    F=X.shape[0];l=W[0];r=W[1];ms=W[2];nu=W[3];zz=W[4];a=W[5];b=W[6];w=W[7];P=W[8:8+F];T=W[8+F:8+2*F]
    for j in range(i,n): l[j]=D[j]+R0[j];b[j]=0.;zz[j]=0.
    cum(l,r,i,n,0)
    for f in range(F):
        cum(X[f],a,i,n,0);p=P[f];t=T[f]
        for j in range(i+1,n): p[j]=a[j]/r[j];t[j]=X[f,j]-l[j]*p[j];b[j]+=t[j]**2
        p[i]=X[f,i]/l[i];t[i]=0.
    for j in range(i,n): b[j]=.5*b[j]/k[j]
    cum(b,ms,i,n,2);w[i]=0.
    for j in range(i+1,n): w[j]=2*ms[j]/r[j]**2*k[j]
    cum(w,a,i,n,1)
    for j in range(i,n): nu[j]=-l[i]*np.exp(a[j])
    L=n-i
    for f in range(F):
        t=T[f]
        for j in range(i+1,n): b[j]=t[j]/r[j]
        b[i]=4*b[i+1]-6*b[i+2]+4*b[i+3]-b[i+4] if L>=5 else (3*b[i+1]-3*b[i+2]+b[i+3] if L==4 else (2*b[i+1]-b[i+2] if L==3 else (b[i+1] if L==2 else 0.)))
        for j in range(i,n): b[j]*=nu[j]
        cum(b,a,i,n,0)
        for j in range(i,n): zz[j]+=a[j]**2
    for j in range(i,n):
        dD[j]=w[j]*nu[j]
        for f in range(F): dX[f,j]=dD[j]*P[f,j]
        dk[j]=0. if j==i else zz[j]*k[j]/(r[j]*nu[j])
@nb.njit(**O)
def run(R0,X0,k0,jump,jmin):
    F,N=X0.shape;K=np.full((N+1)//2,np.nan);n=N;D=np.zeros(N);X=X0.copy();k=k0.copy();W=np.zeros((8+2*F,N));V=np.zeros((8+2*F,N))
    eD=np.zeros((4,N));eX=np.zeros((4,F,N));ek=np.zeros((4,N));PD=np.zeros(N);PX=np.zeros((F,N));Pk=np.zeros(N);cm=0.;tr=np.zeros(3)
    for i in range(0,N,2):
        if i>=n: return i-2,0,K,cm,tr
        rhs(R0,D,X,k,i,n,eD[0],eX[0],ek[0],W);l=W[0];r=W[1];ms=W[2]
        if not l[i]>0: return i-2,0,K,cm,tr
        K[i//2]=-np.log(l[i]/R0[i])
        for j in range(i+1,n):
            y=1-2*ms[j]/r[j];q=abs(l[j]/k[j]-y)
            if not q<=cm: cm=q
            if j>=i+jmin and l[j]/k[j]<-.02 and y<-.02 and cm<.01: tr[0]=i;tr[1]=j;tr[2]=r[j];return i,1,K,cm,tr
        if i+2>N-1: return i,0,K,cm,tr
        for s in range(1,4):
            ii=i+(1 if s<3 else 2);d=2. if s==3 else 1.
            for j in range(ii,n):
                PD[j]=D[j]+d*eD[s-1,j];Pk[j]=k[j]+d*ek[s-1,j]
                for f in range(F): PX[f,j]=X[f,j]+d*eX[s-1,f,j]
            rhs(R0,PD,PX,Pk,ii,n,eD[s],eX[s],ek[s],V)
        nn=n
        for j in range(i+2,n):
            k1=k[j]+(ek[0,j]+2*ek[1,j]+2*ek[2,j]+ek[3,j])/3;dl=(eD[0,j]+2*eD[1,j]+2*eD[2,j]+eD[3,j])/3
            if not (k1>0 and abs(np.log(k1/k[j]))<jump and abs(np.log(V[3,j]/W[3,j]))<jump and abs(dl)<jump*k[j]): nn=j;break
        n=nn
        if n<i+4 and n<N: return i,0,K,cm,tr
        for j in range(i+2,n):
            D[j]+=(eD[0,j]+2*eD[1,j]+2*eD[2,j]+eD[3,j])/3;k[j]+=(ek[0,j]+2*ek[1,j]+2*ek[2,j]+ek[3,j])/3
            for f in range(F): X[f,j]+=(eX[0,f,j]+2*eX[1,f,j]+2*eX[2,f,j]+eX[3,f,j])/3
    return N-1,0,K,cm,tr
def first(v,ps):
    """uniform grid v; ps = list of phi_v arrays -> R0, X, k"""
    N=len(v);dx=v[1]-v[0];R0=np.full(N,dx);X=[];th2=np.zeros(N)
    for p in ps:
        c=np.zeros(N);cum(p*dx,c,0,N,0);X.append((c+v*p)*dx);th2+=(v*p)**2
    q=np.zeros(N);q[1:]=th2[1:]/v[1:]*dx;A=np.zeros(N);cum(q,A,0,N,1);g=np.exp(A);G=np.zeros(N);cum(g*dx,G,0,N,0);k=dx*np.ones(N);k[1:]=dx*g[1:]*v[1:]/G[1:]
    return R0,np.array(X),k
def cls(v,ps):
    """'R' all rays arrive, 'T' trapped, 'U' unresolved; and K at arrival"""
    a=first(v,ps);last,tr,K,cm,t=run(*a,1e9,12)
    if last>=len(v)-1 and cm<.01 and not tr: return 'R',K,cm
    last,tr,K,cm,t=run(*a,.7,12);return ('T' if tr else 'U'),K,(cm,v[int(t[0])],v[int(t[1])],t[2])
def thr(f,R,N,lo,hi,tol=1e-6):
    """f(s,v) -> list of phi_v. bisect the end of 'R'; then smallest found 'T' above"""
    v=np.linspace(0,R,N);assert cls(v,f(lo,v))[0]=='R',cls(v,f(lo,v))[0]
    a,b=lo,hi
    while b-a>tol*b:
        m=(a+b)/2
        if cls(v,f(m,v))[0]=='R': a=m
        else: b=m
    r=a;a,b=r,hi
    if cls(v,f(hi,v))[0]!='T': return r,np.nan
    while b-a>tol*b:
        m=(a+b)/2
        if cls(v,f(m,v))[0]=='T': b=m
        else: a=m
    return r,b
def pulse(v,l,r): return np.where((v>l)&(v<r),30*(v-l)**2*(r-v)**2/(r-l)**5,0.)
if __name__=='__main__':                                   # check against ref.py
    import sys;sys.path.insert(0,'../refcode');import ref
    for N in (401,801):
        v=np.linspace(0,.7,N);p=.4*pulse(v,.2,.6)
        c,K,cm=cls(v,[p]);h=np.array(first(v,[p])[1][0])/(v[1]-v[0]);A,E,C,T,last,n=ref.go(v,np.full(N,v[1]),h);Kr=ref.Klog(E,np.full(E.shape[1],v[1]))[0]
        q=.6;c2,K2,_=cls(v,[q*p,.8*p]);print(N,c,cm,K.max(),'ref diff',np.abs(K-Kr).max(),'rotation (0.6,0.8) diff',np.abs(K2-K).max())
