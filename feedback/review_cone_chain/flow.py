"""Independent linearized flow for the review. Shares with the chain only the stored background states (cone_long_period/st, through solver.load and its interpolation in time).
Unknown: psi = delta h on ingoing rays (Lagrangian nodes), RK4 in t:
  D psi = (aB/x) tau - k V + (B/x) theta (1+a) m,  V=(B/x)(sigma+a theta),  L k = -(1+a) m,  k(x_g)=0.
theta, a, B come from h by my own quadrature (cumulative Gauss-Legendre on a cubic spline of h on a graded grid). Integrals of psi over the rays: trapezoidal rule with a node at x=0 (linear extrapolation).
Convention of the reports: kappa=-zeta, L kappa = theta - a kappa."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np; from scipy.interpolate import CubicSpline
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../cone_long_period',D+'/../ladder']; import solver
SH=.6; GF=3.; GX=6.; W0=.05; BETA=.5                      # constants of CORE_RESPONSE
gq,gw=np.polynomial.legendre.leggauss(4); gq=(gq+1)/2; gw=gw/2
class Bg:
    def __init__(s,nm,n,ng=1500):
        s.nm=nm; s.S,s.h0,s.H=solver.load(D+'/../cone_long_period/st/'+nm); z=np.load(D+'/../cone_long_period/st/'+nm+'.npz'); s.sg0=float(z['sg']); s.n=n; s.dt=s.H/n
        e=.002; s.y=np.linspace(0,np.arcsinh(1/e),ng); s.x=e*np.sinh(s.y); s.x[-1]=1; s.E=s.S.o.ev(s.x)
        x=s.x; d=np.diff(x); s.xq=(x[:-1,None]+d[:,None]*gq); s.wq=d[:,None]*gw
        # rho_c on 2n+1 half steps from sigma=0
        N=2*n; sig=np.arange(N+1)/N; B0=np.array([s.raw(q)['B'][0] for q in sig]); t=sig*s.H; b=B0*np.exp(-t); I=np.r_[0,np.cumsum((b[:-1]+b[1:])/2*np.diff(t))]; tot=I[-1]/(1-np.exp(-s.H)); s.rc_=(tot-I)*np.exp(t); i0=int(np.argmin(s.rc_[:-1])); s.s0=(i0/N+SH/s.H)%1
        s.cache={}
        s.rc=np.array([np.interp(((s.s0+j/N)%1),sig,s.rc_) for j in range(N+1)])
    def raw(s,sig):
        h=s.E@s.S.at(s.h0,min(sig,1.))[0]; c=CubicSpline(s.x,h); x=s.x; hq=c(s.xq); P=np.r_[0,np.cumsum((hq*s.wq).sum(1))]    # int h
        ph=np.r_[h[0],P[1:]/x[1:]]; th=h-ph; th[0]=0
        q=th**2; q[1:]/=x[1:]; q[0]=0; e=CubicSpline(x,q); ig=np.r_[0,np.cumsum((e(s.xq)*s.wq).sum(1))]; g=np.exp(ig-ig[-1]); gc=CubicSpline(x,g); Q=np.r_[0,np.cumsum((gc(s.xq)*s.wq).sum(1))]; gb=np.r_[g[0],Q[1:]/x[1:]]; B=gb/gb[-1]; a=g/gb-1; a[0]=0
        r=B*th; r[1:]/=x[1:]; r[0]=th[1]/x[1]*B[0]; bk=np.r_[0,np.cumsum((CubicSpline(x,r)(s.xq)*s.wq).sum(1))]; ka=bk/B
        return dict(h=h,th=th,a=a,B=B,ka=ka,sg=x*c(x,1))
    def at(s,q):
        """fields at half step q after t0 (0..2n), splined; sign continued through sigma=1"""
        if q not in s.cache:
            v=s.s0+q/(2*s.n); f=1.
            if v>1+1e-13: v-=1; f=s.sg0
            r=s.raw(v); o={k:CubicSpline(s.x,r[k]*(f if k in('th','ka','sg') else 1)) for k in('th','a','B','ka','sg')}; t=r['th']*f; z=np.where(t[2:]*t[1:-1]<0)[0]+1; xf=0.
            for i in z[::-1]:
                p=s.x[i]-t[i]*(s.x[i+1]-s.x[i])/(t[i+1]-t[i])
                if p>.02*s.rc[q]: xf=p; break
            o['xg']=xf if xf>0 else min(1.,GX*s.rc[q]); s.cache={k:v for k,v in s.cache.items() if k>=q-3}; s.cache[q]=o
        return s.cache[q]
def cum(x,f):                                            # x with x[0]=0; trapezoidal rule, columns
    d=np.diff(x)[:,None]; r=np.zeros_like(f); np.cumsum(d*(f[1:]+f[:-1])/2,0,out=r[1:]); return r
def grid(x,P):
    """rays x (increasing, possibly some <=0) -> grid with node 0"""
    i=np.searchsorted(x,0,side='right'); j=max(i-1,0); w=(0-x[j])/(x[j+1]-x[j]); return i,np.r_[0,x[i:]],np.vstack([(1-w)*P[j]+w*P[j+1],P[i:]])
def fields(o,X,Pg,label=True):
    """tau,m,kh/m-independent fields on the grid X (X[0]=0)"""
    f=lambda k:o[k](X)[:,None]; th,a,B,ka=f('th'),f('a'),f('B'),f('ka'); th[0]=0;a[0]=0;ka[0]=0; ix=np.r_[0,1/X[1:]][:,None]
    ps=cum(X,Pg)*ix; ps[0]=Pg[0]; tau=Pg-ps; m=cum(X,2*th*tau*B)*ix/B; m[0]=0
    # B kh = int B(tau-(1+a)ka m)dy/y; tau/y: integrate by parts, psibar(x)-psi(0) form: int B tau dy/y = B(psb-psi0) - int B a (psb-psi0) dy/y
    pd=ps-Pg[0]; kh=pd-cum(X,(B*a*pd+B*(1+a)*ka*m)*ix)/B
    e=(1+a)*m*ix; C=cum(X,e); g=o['xg']; i=min(max(np.searchsorted(X,g),1),len(X)-1); w=(g-X[i-1])/(X[i]-X[i-1]); k=(1-w)*C[i-1]+w*C[i]-C
    return th,a,B,ka,tau,m,kh,k,ix
def rhs(o,x,P):
    i,X,Pg=grid(x,P); th,a,B,ka,tau,m,kh,k,ix=fields(o,X,Pg); V=B*ix*(o['sg'](X)[:,None]+a*th); r=B*ix*(a*tau+th*(1+a)*m)-k*V
    r[0]=-k[0]*float(o['B'](0.)*(o['sg'](1e-4)+0)/1e-4); R=np.empty_like(P); R[i:]=r[1:]; R[:i]=r[0]
    dx=x-o['B'](np.maximum(x,0)); dx[-1]=0; return dx,R
def step(b,j,x,P):
    dt=b.dt; o0,o1,o2=b.at(2*j),b.at(2*j+1),b.at(2*j+2); a1,k1=rhs(o0,x,P); a2,k2=rhs(o1,x+dt/2*a1,P+dt/2*k1); a3,k3=rhs(o1,x+dt/2*a2,P+dt/2*k2); a4,k4=rhs(o2,x+dt*a3,P+dt*k3)
    x=x+dt/6*(a1+2*a2+2*a3+a4); P=P+dt/6*(k1+2*k2+2*k3+k4); x[-1]=1; i=np.searchsorted(x,0,side='right'); s=max(i-3,0); return x[s:],P[s:]
def evolve(b,x,P,cb=None):
    """over [t0,t0+H]. Returns grid with node 0. Overall factor is not removed."""
    if cb: cb(0,x,P)
    for j in range(b.n):
        x,P=step(b,j,x,P)
        if cb: cb(j+1,x,P)
    i,X,Pg=grid(x,P); return X,Pg
def rays(b,N=1500,extra=()):
    """start positions: graded at the center and dense where rays survive; rays only thin out near x=1, so a second set graded at C"""
    e=.01; a=e*np.sinh(np.linspace(0,np.arcsinh(1/e),N//2)); c=1-np.geomspace(1e-7,.9,N-N//2); return np.unique(np.r_[a,c,1.,np.asarray(extra)])
def xi_curve(b):
    """smallest curve >= min(3 rho_c,.95) with dx/dt>=x-B, periodic; at the steps"""
    y=min(.95,GF*b.rc[0]); 
    for lap in range(2):
        Y=[y]
        for j in range(b.n):
            v=lambda q,z:z-float(b.at(q)['B'](z)); h=b.dt; z=Y[-1]; k1=v(2*j,z); k2=v(2*j+1,z+h/2*k1); k3=v(2*j+1,z+h/2*k2); k4=v(2*j+2,z+h*k3); Y.append(max(z+h/6*(k1+2*k2+2*k3+k4),min(.95,GF*b.rc[2*j+2])))
        y=Y[-1]
    return np.array(Y)
class Cone:
    """comparison function psi_1, label constant, and the data of K' at t0; all with this flow"""
    def __init__(c,b,N=1500,verb=True):
        c.b=b; o=b.at(0); x=rays(b,N); X=x.copy(); 
        # psi_0: N=X^2/(1+X^2), X=x/rho_c -> m=JN, tau=(N+a m)/(2 theta), psi=tau+int tau dy/y
        r=b.rc[0]; m=1-np.r_[1,np.arctan(X[1:]/r)*r/X[1:]]; Nn=(X/r)**2/(1+(X/r)**2); th,a=o['th'](X),o['a'](X); t=np.r_[0,(Nn+a*m)[1:]/(2*th[1:])]; p=psi_of(X,t[:,None]); V0=b_V(o,X)
        X1,P1=evolve(b,x,np.c_[p,V0]); u=CubicSpline(X1,P1[:,0]/abs(P1[:,0]).max()); u0=u(X)[:,None]
        X2,P2=evolve(b,x,np.c_[u0,V0]); c.raw=(X2,P2)
        # psi* = u - c V, returns: P2[:,0]-c P2[:,1] = z (u - c V) mod constants, least squares in (z, c, z c)
        ui,Vi=u(X2),CubicSpline(X,V0[:,0])(X2); of=lambda f:f-f[0]; A=np.c_[of(ui),of(Vi)]; al,rs=np.linalg.lstsq(A,of(P2[:,0]),rcond=None)[:2]; be=np.linalg.lstsq(A,of(P2[:,1]),rcond=None)[0]; c.z=al[0]; # P2u=al0 u+al1 V, P2V=be1 V  -> al1-c be1=-z c
        c.c=al[1]/(be[1]-al[0]); c.shift=be[1]; c.u,c.V=u,CubicSpline(X,V0[:,0]); c.xi=xi_curve(b); c.x0=c.xi[0]
        X=np.unique(np.r_[X,c.x0]); c.X=X; F=fields(o,X,(u(X)-c.c*c.V(X))[:,None]); s=np.sign(F[5][-1,0]); c.s=s; c.ps=s*(u(X)-c.c*c.V(X)); c.tau=s*F[4][:,0]; c.m=s*F[5][:,0]; c.i=int(np.where(X==c.x0)[0][0]); c.mi=c.m[c.i]; c.kh=s*F[6][:,0]
        c.th,c.a,c.B=F[0][:,0],F[1][:,0],F[2][:,0]; c.rho=CubicSpline(X[c.i:],(c.tau/np.where(c.m==0,1,c.m))[c.i:]); c.rin=CubicSpline(X[:c.i+1],c.tau[:c.i+1]/c.mi)
        if verb: print(b.nm,'n',b.n,'rays',len(x),'H %.6f'%b.H,'x_i(t0) %.4f rho_c %.4f'%(c.x0,r),'| multiplier %.6g rate %.4f, shift multiplier rate %.4f'%(c.z,np.log(abs(c.z))/b.H,np.log(abs(be[1]))/b.H),'| label constant %.4g'%c.c,'| min m*/m*(1) on x>=x_i %.3f'%(c.m[c.i:]/c.m[-1]).min(),flush=True)
    def data(c,r,X=None):
        """psi' in K' (m'_i=m*_i) from r(x), |r|<=1: outer drho=w0 r, core dtau=beta w0 m_i r (one constraint repaired by a shift of r where possible). r: array (len(X),k) on c.X"""
        X=c.X; i=c.i; r=np.atleast_2d(r.T).T; o=c.b.at(0); w0=c.w0 if hasattr(c,'w0') else W0; th,a,B=c.th[:,None],c.a[:,None],c.B[:,None]
        ker=cum_row(X[:i+1],2*(c.th*c.B)[:i+1]); q=r[:i+1].copy(); 
        for _ in range(60): v=ker@q; q=np.clip(q-np.sign(ker)[:,None]*v/abs(ker).sum(),-1,1)
        t=np.zeros_like(r); t[:i+1]=c.tau[:i+1,None]+BETA*w0*c.mi*q
        rho=(c.tau/np.where(c.m==0,1,c.m))[i:,None]+w0*r[i:]; l=np.log(X[i:]); f=2*th[i:]*rho-(1+a[i:]); m=c.mi*np.exp(np.vstack([0*f[:1],np.cumsum(np.diff(l)[:,None]*(f[1:]+f[:-1])/2,0)])); t[i+1:]=(rho*m)[1:]; return psi_of(X,t),q
    def test(c,X,P):
        """membership of the image: (max outer |drho|/w0, max core ratio, growth of m(1), min m/m(1) on [x_i,1])"""
        o=c.b.at(2*c.b.n); F=fields(o,X,P); t,m=F[4],F[5]; s=np.sign(c.z); q=X>=c.xi[-1]; w0=c.w0 if hasattr(c,'w0') else W0
        Em=np.array([np.interp(c.xi[-1],X,m[:,k]) for k in range(P.shape[1])]); sb=c.b.sg0          # theta changes sign with sg0
        do=abs(t[q]/m[q]-sb*c.rho(X[q])[:,None]).max(0)/w0; dc=abs(t[~q]/Em-sb*c.rin(X[~q])[:,None]).max(0)/(BETA*w0); return do,dc,(m[-1]*s*sb/c.m[-1]),(m[q]/m[-1]).min(0)
def b_V(o,X): v=np.zeros(len(X)); v[1:]=o['B'](X[1:])/X[1:]*(o['sg'](X[1:])+o['a'](X[1:])*o['th'](X[1:])); v[0]=v[1]+(v[1]-v[2])*X[1]/(X[2]-X[1]); return v[:,None]
def cum_row(x,w): d=np.diff(x); r=np.zeros(len(x)); r[1:]+=d/2; r[:-1]+=d/2; return r*w
def psi_of(X,t):
    """psi=tau+int_0^x tau dy/y; tau=O(x) on the first cell for the comparison part"""
    l=np.log(X[1:]); I=np.vstack([0*t[:1],t[1:2],t[1:2]+np.cumsum(np.diff(l)[:,None]*(t[2:]+t[1:-1])/2,0)]); return t+I
