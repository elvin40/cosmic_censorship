"""Reference code. Double-null coordinates (u,v), center on the diagonal u=v, both labels = initial radius, both mapped to one uniform variable x (step 1).
Unknowns on each ingoing ray: D = r_x - (r_x at u=0), X = (r phi)_x, k = r_x/(1-mu) = Omega^2/(-4 r_u). k > 0 also where r_x <= 0, so the scheme passes through marginally trapped spheres.
Cone (all from the center): r = int r_x, psi = int X, phi = psi/r, th = X - r_x phi (= r phi_x), m = int th^2/(2k), w = 2 m k/r^2, r_u = -r_x(center) exp(int w), z = r phi_u = -int r_u phi_x.
Evolution: (r_x)_u = w r_u, X_u = w r_u phi, k_u = k z^2/(r r_u) (ingoing constraint).  NOT used after the first cone: outgoing constraint, i.e. c = r_x/k - (1 - 2m/r) = 0 -> error monitor, on all spheres; at the center it reads k = r_x.
Runge-Kutta 4 over two cells, four-point quadrature. Arrays (M,N): truncated Taylor series in one parameter. No division by r_x, no exponential of a time integral along a ray.
Trimming: the outermost rays are dropped (causally exact) when one step changes k, r_u or r_x/k there by more than `jump`."""
import numpy as np,numba as nb
O=dict(cache=True,error_model='numpy')
REG,TRAP,UNR=0,1,2
@nb.njit(**O)
def mul(a,b,c,i,n):
    for m in range(a.shape[0]-1,-1,-1):
        for j in range(i,n):
            s=0.
            for q in range(m+1): s+=a[q,j]*b[m-q,j]
            c[m,j]=s
@nb.njit(**O)
def div(a,b,c,i,n):
    for j in range(i,n):
        for m in range(a.shape[0]):
            s=a[m,j]
            for q in range(1,m+1): s-=b[q,j]*c[m-q,j]
            c[m,j]=s/b[0,j]
@nb.njit(**O)
def ex(a,c,i,n):
    for j in range(i,n):
        c[0,j]=np.exp(a[0,j])
        for m in range(1,a.shape[0]):
            s=0.
            for q in range(1,m+1): s+=q*a[q,j]*c[m-q,j]
            c[m,j]=s/m
@nb.njit(**O)
def cum(f,c,i,n,van):
    """integral from the center i. van = order to which f vanishes there; used only when fewer than 4 rays are left"""
    L=n-i
    for m in range(f.shape[0]):
        g=f[m];o=c[m];o[i]=0.
        if L>=4:
            o[i+1]=(9*g[i]+19*g[i+1]-5*g[i+2]+g[i+3])/24
            for j in range(i+1,n-2): o[j+1]=o[j]+(13*(g[j]+g[j+1])-g[j-1]-g[j+2])/24
            o[n-1]=o[n-2]+(9*g[n-1]+19*g[n-2]-5*g[n-3]+g[n-4])/24
        elif L==3:
            if van==2:                                   # a x^2 + b x^3
                a=(8*g[i+1]-g[i+2])/4;b=(g[i+2]-4*g[i+1])/4;o[i+1]=a/3+b/4;o[i+2]=8*a/3+4*b
            else: o[i+1]=(5*g[i]+8*g[i+1]-g[i+2])/12;o[i+2]=(g[i]+4*g[i+1]+g[i+2])/3
        elif L==2: o[i+1]=(g[i+1]/3 if van==2 else (g[i]+g[i+1])/2)
@nb.njit(**O)
def rhs(R0,D,X,k,i,n,dD,dX,dk,W):
    """W rows: 0 r_x,1 r,2 phi,3 th,4 m,5 r_u,6 z, 7.. work"""
    M=D.shape[0];l=W[0];r=W[1];p=W[2];t=W[3];ms=W[4];nu=W[5];z=W[6];a=W[7];b=W[8];w=W[9];f=W[10]
    for m in range(M):
        for j in range(i,n): l[m,j]=D[m,j]+(R0[j] if m==0 else 0.)
    cum(l,r,i,n,0);cum(X,a,i,n,0);div(a,r,p,i+1,n);div(X,l,p,i,i+1)
    mul(l,p,a,i,n)
    for m in range(M):
        t[m,i]=0.
        for j in range(i+1,n): t[m,j]=X[m,j]-a[m,j]
    mul(t,t,a,i,n);div(a,k,b,i,n)
    for m in range(M):
        for j in range(i,n): b[m,j]*=.5
    cum(b,ms,i,n,2)
    div(ms,r,a,i+1,n);div(a,r,b,i+1,n);mul(b,k,w,i+1,n)
    for m in range(M):
        w[m,i]=0.
        for j in range(i+1,n): w[m,j]*=2
    cum(w,a,i,n,1);ex(a,b,i,n)
    for j in range(i,n):
        for m in range(M):
            s=0.
            for q in range(m+1): s+=l[q,i]*b[m-q,j]
            nu[m,j]=-s
    div(t,r,f,i+1,n)
    for m in range(M):                                   # phi_x at the center by extrapolation
        L=n-i;g=f[m]
        g[i]=4*g[i+1]-6*g[i+2]+4*g[i+3]-g[i+4] if L>=5 else (3*g[i+1]-3*g[i+2]+g[i+3] if L==4 else (2*g[i+1]-g[i+2] if L==3 else (g[i+1] if L==2 else 0.)))
    mul(f,nu,a,i,n);cum(a,z,i,n,0)
    mul(w,nu,dD,i,n);mul(dD,p,dX,i,n)
    for m in range(M):
        for j in range(i,n): z[m,j]=-z[m,j]
    mul(z,z,a,i,n);mul(a,k,b,i,n);div(b,r,a,i+1,n);div(a,nu,dk,i+1,n)
    for m in range(M): dk[m,i]=0.
@nb.njit(**O)
def run(R0,X0,k0,store,trapstop,jump,jmin):
    """R0 = r_x on the first cone. returns
    A[cone//2, q, m, ray] (store 1: q=0 only; 2: all): q=0 D, 1 r, 2 r_u, 3 m, 4 k
    E[m,cone//2] = D at arrival
    C[cone//2, :]: 0 r_x center,1 phi center,2 k/r_x-1 center,3 max |c| on cone (index>=4 from center),4 max mu,5 r there,6 index there,7 active rays,8 max|c| all spheres, 9 phi_x center
    T: 0 cone of first trapped sphere,1 ray,2 r,3 r_x/k there,4 1-2m/r there,5 max|c| on all spheres with ray label <= that ray, all cones so far ; last cone index reached, n active at the end"""
    M,N=X0.shape;H=(N-1)//2+1;S=H if store else 1
    A=np.zeros((S,7 if store>1 else 1,M,N));E=np.zeros((M,H));C=np.full((H,10),np.nan);T=np.full(6,np.nan);n=N
    D=np.zeros((M,N));X=X0.copy();k=k0.copy()
    W=np.zeros((11,M,N));V=np.zeros((11,M,N));e=[np.zeros((3,M,N)) for _ in range(4)];P=np.zeros((3,M,N));cm=0.;rm=np.zeros(N)
    for i in range(0,N,2):
        if i>=n: return A,E,C,T,i-2,n
        h=i//2;rhs(R0,D,X,k,i,n,e[0][0],e[0][1],e[0][2],W)
        l=W[0,0];r=W[1,0];ms=W[4,0];C[h,0]=l[i];E[:,h]=D[:,i];C[h,1]=W[2,0,i];C[h,2]=k[0,i]/l[i]-1;C[h,7]=n;C[h,9]=W[10,0,i]
        c4=0.;ca=0.;mm=0.;im=i;jt=-1;pm=0.
        for j in range(i+1): pm=max(pm,rm[j])
        for j in range(i+1,n):
            y=1-2*ms[j]/r[j];q=abs(l[j]/k[0,j]-y)
            if not q<=ca: ca=q
            if j>=i+4 and not q<=c4: c4=q
            if not q<=rm[j]: rm[j]=q
            if not rm[j]<=pm: pm=rm[j]
            if 1-y>mm: mm=1-y;im=j
            if jt<0 and j>=i+jmin and l[j]/k[0,j]<-.02 and y<-.02 and pm<.01: jt=j;cm=pm
        C[h,3]=c4;C[h,4]=mm;C[h,5]=r[im];C[h,6]=im-i;C[h,8]=ca
        if not (l[i]>0) or not np.isfinite(ca): return A,E,C,T,i-2,n
        if store:
            for m in range(M):
                for j in range(i,n): A[h,0,m,j]=D[m,j]
                if store>1:
                    for j in range(i,n): A[h,1,m,j]=W[1,m,j];A[h,2,m,j]=W[5,m,j];A[h,3,m,j]=W[4,m,j];A[h,4,m,j]=k[m,j];A[h,5,m,j]=W[3,m,j];A[h,6,m,j]=W[6,m,j]
        if jt>0 and trapstop:
            T[0]=i;T[1]=jt;T[2]=r[jt];T[3]=l[jt]/k[0,jt];T[4]=1-2*ms[jt]/r[jt];T[5]=cm;return A,E,C,T,i,n
        if i+2>N-1: return A,E,C,T,i,n
        for s in range(1,4):
            ii=i+(1 if s<3 else 2);d=2. if s==3 else 1.
            for m in range(M):
                for j in range(ii,n): P[0,m,j]=D[m,j]+d*e[s-1][0,m,j];P[1,m,j]=X[m,j]+d*e[s-1][1,m,j];P[2,m,j]=k[m,j]+d*e[s-1][2,m,j]
            rhs(R0,P[0],P[1],P[2],ii,n,e[s][0],e[s][1],e[s][2],V)
        nn=n
        for j in range(i+2,n):
            k1=k[0,j]+(e[0][2,0,j]+2*e[1][2,0,j]+2*e[2][2,0,j]+e[3][2,0,j])/3;dl=(e[0][0,0,j]+2*e[1][0,0,j]+2*e[2][0,0,j]+e[3][0,0,j])/3
            ok=k1>0 and abs(np.log(k1/k[0,j]))<jump and abs(np.log(V[5,0,j]/W[5,0,j]))<jump and abs(dl)<jump*k[0,j]
            if not ok: nn=j;break
        n=nn
        if n<i+4 and n<N: return A,E,C,T,i,n
        for m in range(M):
            for j in range(i+2,n):
                D[m,j]+=(e[0][0,m,j]+2*e[1][0,m,j]+2*e[2][0,m,j]+e[3][0,m,j])/3
                X[m,j]+=(e[0][1,m,j]+2*e[1][1,m,j]+2*e[2][1,m,j]+e[3][1,m,j])/3
                k[m,j]+=(e[0][2,m,j]+2*e[1][2,m,j]+2*e[2][2,m,j]+e[3][2,m,j])/3
    return A,E,C,T,N-1,n
@nb.njit(**O)
def first(R0,h):
    """k on the first cone from the outgoing constraint: k = r_x g/gbar, g = exp int th^2 dr/r (r_x = R0, data h = d(r phi)/dr, series)"""
    M,N=h.shape;l=np.zeros((M,N));l[0]=R0;X=np.zeros((M,N));a=np.zeros((M,N));b=np.zeros((M,N));c=np.zeros((M,N));r=np.zeros((M,N));g=np.zeros((M,N));mul(h,l,X,0,N)
    cum(l,r,0,N,0);cum(X,a,0,N,0);div(a,r,b,1,N)
    for m in range(M):
        a[m,0]=0.
        for j in range(1,N): a[m,j]=h[m,j]-b[m,j]
    mul(a,a,b,0,N);mul(b,l,c,0,N);div(c,r,b,1,N)
    for m in range(M): b[m,0]=0.
    cum(b,a,0,N,1);ex(a,g,0,N);mul(g,l,b,0,N);cum(b,a,0,N,0);mul(b,r,c,0,N);k=np.zeros((M,N));div(c,a,k,1,N)
    k[:,0]=0.;k[0,0]=R0[0]
    return X,k
# ---------- grids: v(x), dv/dx, x=0..N-1. N odd.
def lin(R,N): return np.linspace(0,R,N),np.full(N,R/(N-1))
def clus(R,N,c,eps,f=.7):
    """fraction f of the rays clustered at c with core width eps"""
    s=lambda v:(1-f)*v/R+f*(np.arcsinh((v-c)/eps)+np.arcsinh(c/eps))/(np.arcsinh((R-c)/eps)+np.arcsinh(c/eps));x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.full(N,float(R))
    for _ in range(110):
        m=(lo+hi)/2;q=s(m)<x;lo=np.where(q,m,lo);hi=np.where(q,hi,m)
    v=hi;v[0]=0;v[-1]=R;return v,1/((1-f)/R+f/(np.arcsinh((R-c)/eps)+np.arcsinh(c/eps))/np.sqrt((v-c)**2+eps**2))/(N-1)
def go(v,vp,H,store=0,trap=False,jump=.7,jmin=12):
    H=np.atleast_2d(np.asarray(H,float));X,k=first(vp,H);return run(vp,X,k,store,trap,jump,jmin)
def Klog(D,vp):
    """series of K=-log(1+D/vp), D (M,...,N)"""
    M=D.shape[0];d=D/vp;K=np.zeros_like(d);K[0]=-np.log1p(d[0])
    for m in range(1,M):
        s=m*d[m]
        for q in range(1,m): s=s+q*K[q]*d[m-q]
        K[m]=-s/(m*(1+d[0]))
    return K

TOL=.01
def one(v,vp,h,**q):
    """single resolution: REG = all rays arrive and max|c|<TOL on every sphere; TRAP = sphere with r_x/k<-0.02 and 1-2m/r<-0.02, at least jmin cells from the center, max|c|<TOL in its past; else UNR"""
    A,E,C,T,last,n=go(v,vp,h,jump=1e9);K=Klog(E,vp[::2])[0];m=np.max(C[:,8])          # no trimming; nan -> not regular
    if last>=len(v)-1 and m<TOL: return REG,K,C,(m,K.max())
    A,E,C,T,last,n=go(v,vp,h,trap=True,**q);K=Klog(E,vp[::2])[0]
    if np.isfinite(T[0]): return TRAP,K,C,(v[int(T[0])],v[int(T[1])],*T[2:])
    return UNR,K,C,(last,n)
def classify(f,s,gr,N,**q):
    """three classes; both grids gr(N), gr(2N-1) must give the same class. REG also needs K at arrival equal to 1 % (floor 1e-3); TRAP also needs the trapped spheres to have r equal within a factor 2"""
    a,b=[one(*g,s*f(g[0]),**q) for g in (gr(N),gr(2*N-1))]
    if a[0]!=b[0] or a[0]==UNR: return UNR,a,b
    if a[0]==REG and np.max(abs(a[1]-b[1][::2])/(b[1][::2]+.1))>.01: return UNR,a,b
    if a[0]==TRAP and not .5<a[3][2]/b[3][2]<2: return UNR,a,b
    return a[0],a,b
def bracket(cls,lo,hi,tol):
    """cls(lo)=REG, cls(hi)=TRAP. Returns last verified regular and first verified trapped amplitude: each side is bisected separately, an unresolved run belongs to neither"""
    a,b=lo,hi
    while b-a>tol*b:                      # boundary of REG
        m=(a+b)/2
        if cls(m)==REG: a=m
        else: b=m
    r=a;a,b=r,hi
    while b-a>tol*b:                      # boundary of TRAP
        m=(a+b)/2
        if cls(m)==TRAP: b=m
        else: a=m
    return r,b
