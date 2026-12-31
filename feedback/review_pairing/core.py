"""Referee's code. K at the last ray v[-1] of the data h on the grid v, its exact discrete gradient (hand-written reverse sweep), and exact Hessian (complex step through the gradient).
f = density of an added field with infinitely short wavelength (null dust): theta^2 -> theta^2 + f exp(2K). df K = response to dust at one radius = diagonal part of Hess K at infinite frequency.
Labels (y,v), Heun step per ray, trapezoid sums."""
import sys,numpy as np,numba as nb,scipy.linalg as sl
FB='<repo>/feedback/'
C0=1.125-np.pi**2/12   # self term of a uniform cell: makes K at the center minus log g equal to its value for a resolved wave of short wavelength (-f), checked in dustcal.py
@nb.njit(cache=True,error_model='numpy')
def cone(v,h,K,f,i,N,A,kd,F):
    """A rows: 0 l,1 dr,2 r,3 I,4 t,5 q,6 g,7 w,8 Q,9 e2K"""
    l0=np.exp(-K[i]);z=0*l0;r=z;I=z;L=C0*f[i]/(l0*l0);Q=z;qp=z;wp=z;lp=l0;A[0,i]=l0;A[5,i]=z;A[7,i]=z;kd[i]=z;F[i]=z
    for j in range(i+1,N):
        l=np.exp(-K[j]);dr=(v[j]-v[j-1])*(l+lp)/2;r=r+dr;I=I+dr*(h[j]+h[j-1])/2;t=h[j]-I/r;e=1/(l*l);s=t*t+f[j]*e;q=s/r;L=L+dr*(q+qp)/2;g=np.exp(L);w=s*g;Q=Q+dr*(w+wp)/2
        kd[j]=l0*Q/(r*r);F[j]=kd[j]*t;A[0,j]=l;A[1,j]=dr;A[2,j]=r;A[3,j]=I;A[4,j]=t;A[5,j]=q;A[6,j]=g;A[7,j]=w;A[8,j]=Q;A[9,j]=e;lp=l;qp=q;wp=w
@nb.njit(cache=True,error_model='numpy')
def back(v,h,f,i,N,A,kd,ka,Fa,ha,Ka,fa):
    """adds the transposed derivative of cone applied to (ka,Fa)"""
    l0=A[0,i];z=0*l0;rb=z;Ib=z;Lb=z;Qb=z;lpb=z;hpb=z;qpb=z;wpb=z;eb=z
    for j in range(N-1,i,-1):
        dr=A[1,j];r=A[2,j];I=A[3,j];t=A[4,j];q=A[5,j];g=A[6,j];w=A[7,j];s=q*r;hm=(h[j]+h[j-1])/2
        kb=ka[j]+Fa[j]*t;tb=Fa[j]*kd[j];eb=eb+kb*A[8,j]/(r*r);Qb=Qb+kb*l0/(r*r);rb=rb-2*kb*kd[j]/r
        db=Qb*(w+A[7,j-1])/2;wb=wpb+Qb*dr/2;wpb=Qb*dr/2;sb=wb*g;Lb=Lb+wb*w
        db=db+Lb*(q+A[5,j-1])/2;qb=qpb+Lb*dr/2;qpb=Lb*dr/2;sb=sb+qb/r;rb=rb-qb*q/r
        tb=tb+2*t*sb;e=A[9,j];fa[j]+=sb*e;hb=hpb+tb;Ib=Ib-tb/r;rb=rb+tb*I/(r*r)
        db=db+Ib*hm;hb=hb+Ib*dr/2;hpb=Ib*dr/2;db=db+rb;d=v[j]-v[j-1];lb=lpb+db*d/2;lpb=db*d/2
        ha[j]+=hb;Ka[j]+=2*f[j]*e*sb-lb*A[0,j]
    ha[i]+=hpb;Ka[i]-=(lpb+eb)*l0;fa[i]+=C0*Lb/(l0*l0);Ka[i]+=2*C0*f[i]*Lb/(l0*l0)
@nb.njit(cache=True,error_model='numpy')
def grad(v,h0,f):
    """K(v[-1]), dK/dh0, dK/df"""
    N=len(v);Hs=np.zeros((2,N,N),h0.dtype);Ks=np.zeros((2,N,N),h0.dtype);h=h0.copy();K=0*h0;a=0*h0;b=0*h0;c=0*h0;e=0*h0;A=np.zeros((10,N),h0.dtype)
    for i in range(N-1):
        d=v[i+1]-v[i];cone(v,h,K,f,i,N,A,a,b);Hs[0,i]=h;Ks[0,i]=K;hp=h+d*b;Kp=K+d*a;Hs[1,i]=hp;Ks[1,i]=Kp;cone(v,hp,Kp,f,i+1,N,A,c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    ha=0*h0;Ka=0*h0;fa=0*h0;Ka[N-1]+=1;out=K[N-1]
    for i in range(N-2,-1,-1):
        d=v[i+1]-v[i];ka=d/2*Ka;Fa=d/2*ha;ka[:i+1]=0;Fa[:i+1]=0;ya=0*h0;Ya=0*h0
        cone(v,Hs[1,i],Ks[1,i],f,i+1,N,A,c,e);back(v,Hs[1,i],f,i+1,N,A,c,ka,Fa,ya,Ya,fa)
        ka=ka+d*Ya;Fa=Fa+d*ya;ka[:i+1]=0;Fa[:i+1]=0;ha=ha+ya;Ka=Ka+Ya
        cone(v,Hs[0,i],Ks[0,i],f,i,N,A,a,b);back(v,Hs[0,i],f,i,N,A,a,ka,Fa,ha,Ka,fa)
    return out,ha,fa
@nb.njit(cache=True,error_model='numpy')
def allK(v,h0,muth=.9995):
    """code (0 all rays arrive), rays arrived, K on all rays"""
    N=len(v);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);A=np.zeros((10,N));f=np.zeros(N)
    for i in range(N-1):
        cone(v,h,K,f,i,N,A,a,b);J=0.;gp=1.
        for j in range(i+1,N):
            J+=A[1,j]*(A[6,j]+gp)/2;gp=A[6,j]
            if not 1-J/A[2,j]/gp<muth: return 1,i,K
        d=v[i+1]-v[i];hp=h+d*b;Kp=K+d*a;cone(v,hp,Kp,f,i+1,N,A,c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
        if not K[N-1]<50.: return 1,i,K
    return 0,N,K
@nb.njit(cache=True,error_model='numpy')
def hess(v,h,f):
    """exact Hessian by complex step; f fixed"""
    N=len(v);H=np.zeros((N,N));z=h.astype(np.complex128);fc=f.astype(np.complex128)
    for k in range(N):
        z[k]=h[k]+1e-40j;H[k]=grad(v,z,fc)[1].imag/1e-40;z[k]=h[k]
    return (H+H.T)/2
def thr(v,h,tol=1e-12,g=None):
    f=lambda a:allK(v,a*h)[0]!=0
    assert np.isfinite(h).all() and np.isfinite(v).all()
    hi=.02/np.ptp(h) if g is None else g*.7
    while f(hi): hi/=2
    while not f(hi): hi*=1.1
    lo=hi/1.1
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m in(lo,hi): break
        if f(m): hi=m
        else: lo=m
    return lo
def pencil(v,h,full=False):
    """relative to Hess K2 on all grid functions modulo constants: smallest eigenvalue, dK H^-1 dK, K, min over radii of the dust ratio"""
    z=0*v;H=hess(v,h,z);W=hess(v,z,z);K,g,fa=grad(v,h,z);f0=grad(v,z,z)[2];s=slice(0,-1);D=1/np.sqrt(np.diag(W)[s]);A=H[s,s]*D[:,None]*D;B=W[s,s]*D[:,None]*D;w,U=sl.eigh(A,B,subset_by_index=[0,2]);y=g[s]*D
    q=fa[1:]/f0[1:];k=int(np.argmin(q));o=(w[0],float(y@np.linalg.solve(A,y)),float(K),float(q[k]),v[1+k])
    return (o,w,U*D[:,None],q,g,H,W) if full else o
def lin(N): return np.linspace(0,1,N+1)
def two(N,e0,e1,p):
    """grid on [0,1] clustered at both ends"""
    x=np.linspace(0,1,4*N+1);t=np.linspace(0,1,200001);d=1+(p/np.log(1/e0)/(t+e0) if e0<1 else 0)+(p/np.log(1/e1)/(1-t+e1) if e1<1 else 0);c=np.r_[0,np.cumsum((d[1:]+d[:-1])/2)];return np.interp(np.linspace(0,1,N+1),c/c[-1],t)
if __name__=='__main__':
    import time;sys.path.insert(0,FB+'review_scan');import dn
    for N in (100,200,400):
        v=lin(N);h=np.cos(9*v)+v**2;t=time.time();s=thr(v,h);t1=time.time()-t;h=h*s*.95;z=0*v;K,g,fa=grad(v,h,z);t=time.time();grad(v,h.astype(complex),z.astype(complex));t2=time.time()-t
        d=np.sin(5*v);e=1e-5;x=(allK(v,h+e*d)[2][-1]-allK(v,h-e*d)[2][-1])/2/e;i=N//2;df=z.copy();df[i]=1e-4;y=(grad(v,h,df)[0]-grad(v,h,-df)[0])/2e-4;P,M=grad(v,h+e*d,z)[1],grad(v,h-e*d,z)[1]
        print(N,'thr',s,'t',round(t1,2),round(t2,3),'K',K,dn.run(v,h,.9995)[2][-1],'grad',g@d,x,'dust',fa[i],y,flush=True)
        t=time.time();H=hess(v,h,z);print('  hess t %.2f'%(time.time()-t),d@H@d,d@(P-M)/2/e,'null',abs(H.sum(0)).max(),'pencil',pencil(v,h),flush=True)
    a,b=np.meshgrid(v,v,indexing='ij');N2=1/(1-v[1:-1])-1;f0=grad(v,z,z)[2];print('dust weight at h=0 against 1/(V-w)-1/V:',(f0[1:-1]/np.diff(v)[:-1]/N2)[[5,100,200,300,390]])
