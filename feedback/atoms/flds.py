"""Fields on all cones (evo copied from pairing/pair.py) and derived quantities. Row i = cone y=v_i, column j = ray v_j.
r, phi, L=log g, K, h; lam=e^-K=r_v, C=e^{-Kc(y)}, c=g C, nu=-r_y=gbar C, om=1-mu=gbar/g, M=r mu, b=lam/om, Z=log b(0,v)/b(y,v)=int zeta^2 nu/r dy.
Random data: dat(seed) -> pair (h1,h2) as functions, amplitudes relative to threshold."""
import numpy as np,numba as nb,dn
@nb.njit(cache=True,error_model='numpy')
def cone(v,h,K,i,N,R,P,LG,LB,kd,F):
    lam=np.exp(-K[i]);ec=lam;r=I=L=J=Q=0.;tp=qp=0.;gp=1.;lp=lam;hp=h[i];R[i]=0;P[i]=h[i];LG[i]=0;LB[i]=0;kd[i]=0;F[i]=0;mm=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;r+=dr;I+=dr*(h[j]+hp)/2;p=I/r;t=h[j]-p;q=t*t/r;L+=dr*(q+qp)/2;g=np.exp(L);J+=dr*(g+gp)/2;Q+=dr*(t*t*g+tp*tp*gp)/2
        kd[j]=ec*Q/(r*r);F[j]=kd[j]*t;R[j]=r;P[j]=p;LG[j]=L;LB[j]=np.log(J/r);m=1-J/r/g
        if not m<=mm: mm=m
        lp=l;hp=h[j];tp=t;qp=q;gp=g
    return mm
@nb.njit(cache=True,error_model='numpy')
def evo(v,h0):
    N=len(v);A=np.full((7,N,N),np.nan);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);T=np.zeros((4,N));mx=0.
    for i in range(N):
        A[4,i,i:]=K[i:];A[5,i,i:]=h[i:];m=cone(v,h,K,i,N,A[0,i],A[1,i],A[2,i],A[3,i],a,b);A[6,i,i:]=a[i:];mx=max(mx,m)
        if not m<.9999: return A,m
        if i==N-1: break
        d=v[i+1]-v[i];hp=h.copy();Kp=K.copy()
        for j in range(i+1,N): hp[j]+=d*b[j];Kp[j]+=d*a[j]
        cone(v,hp,Kp,i+1,N,T[0],T[1],T[2],T[3],c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    return A,mx
def base(v,h):
    A,mx=evo(v,h)
    if not mx<.9999: return None
    r,ph,L,Lb,K,H,k=A;C=np.exp(-np.diag(K))[:,None]
    with np.errstate(all='ignore'):
        lam=np.exp(-K);g=np.exp(L);gb=np.exp(Lb);om=gb/g;M=k*r*r/(g*C);b=lam/om;Z=np.log(b[:1])-np.log(b)   # k=cM/r^2
    return dict(r=r,ph=ph,L=L,K=K,h=H,k=k,C=C+0*r,lam=lam,g=g,c=g*C,nu=gb*C,om=om,mu=1-om,M=M,b=b,Z=Z,th=H-ph,mx=mx)
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
def thr(v,h,tol=1e-7):
    a=.01/np.abs(h).max()
    while dn.run(v,a*h)[0]==0:a*=1.15
    lo,hi=a/1.15,a
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if dn.run(v,m*h)[0]==0: lo=m
        else: hi=m
    return lo
def rnd(g):
    """random profile on [0,1]"""
    t=g.integers(6)
    if t==0: c,w=g.uniform(.1,.85),g.uniform(.05,.2);return lambda v:G(v,c,w)
    if t==1: n=g.integers(2,5);a,c,w=g.normal(size=n),g.uniform(.05,.9,n),g.uniform(.04,.18,n);return lambda v:sum(x*G(v,p,q) for x,p,q in zip(a,c,w))
    if t==2: n=9;a=g.normal(size=n)*np.exp(-np.arange(n)/g.uniform(2,9));return lambda v:sum(x*np.cos(np.pi*(k+1)*v) for k,x in enumerate(a))
    if t==3: c,w,f,p=g.uniform(.25,.8),g.uniform(.08,.25),g.uniform(15,45),g.uniform(0,6);return lambda v:G(v,c,w)*np.cos(f*v+p)
    if t==4: a,c=g.normal(size=3),np.sort(g.uniform(.1,.95,3));return lambda v:sum(x*np.tanh((v-p)/.05) for x,p in zip(a,c))
    c,w=g.uniform(.6,.88),g.uniform(.04,.08);f=g.uniform(0,40);return lambda v:G(v,c,w)*np.cos(f*(v-c))
v0=np.linspace(0,1,321)
def pair(sd):
    g=np.random.default_rng(7000+sd);X=[.15,.5,.8,.9,.97,.99,.999];f1,f2=rnd(g),rnd(g);x1,x2=g.choice(X,2);s1=thr(v0,f1(v0))*x1;q=g.choice([-1,1]);kind=('far','close','opposite')[sd%3]
    s2=thr(v0,f2(v0))
    if kind=='far': a,b=(lambda v:s1*f1(v)),(lambda v:q*s2*x2*f2(v))
    elif kind=='close':
        e=g.choice([.003,.01,.03,.1]);t=e*(1-x1)**.5*s2
        while dn.run(v0,s1*f1(v0)+t*f2(v0))[0] or dn.run(v0,s1*f1(v0)-t*f2(v0))[0]: t/=2
        a,b=(lambda v:s1*f1(v)+t*f2(v)),(lambda v:s1*f1(v)-t*f2(v))
    else: a,b=(lambda v:s1*(f1(v))),(lambda v:s1*f1(v)*g0)
    if kind=='opposite':
        g0=g.uniform(-1,.9);m=s1*f1(v0);b=lambda v:s1*g0*f1(v)+.0*v
    return kind,(x1,x2),a,b
