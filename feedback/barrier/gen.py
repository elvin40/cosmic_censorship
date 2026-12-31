"""Half-period map of the linearized flow as a dense matrix. Unknown W=d_xi(delta h) at fixed (t,xi), t=-log r_C, xi=-log(1-r/r_C); W=e^{-beta xi} v, v is the stored vector, slope of v copied at the far end.
Generator L(t)=L0(t)+eps*M(t). L0 = wave equation on the fixed metric (test field): (1-rho)W' + (2p-rho)W + x (p/x)' * theta_dot, theta_dot=(1/x)int x W.
M = d_xi( pdot*theta - rhodot*w ) = whole response of the metric. Reflection h->-h after H is included, so the multiplier of the amplitude h of the test field is +1."""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); FB=os.path.dirname(HERE); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','2'); sys.dont_write_bytecode=True
sys.path[:0]=[FB+'/echoing',FB+'/inequality']
import numpy as np; from per import march,slice_,center,P0; from sim import Grid; from scipy.interpolate import CubicSpline
class Bg:
    """alternating (dr=0) or self-similar (dr=drift per P) interior from its center function; h(t,xi) by splines"""
    def __init__(s,c,P,X=16.,d=.05,L=40.,dr=0.,every=4):
        S=march(c,P,L=L,dr=dr); s.ok=S is not None
        if not s.ok: return
        n=S['n']; s.alt=dr==0; s.H=P/2 if s.alt else 1.; s.G=G=Grid(X,d); s.S=S; s.X,s.d=X,d
        ii=range(0,n//2,every) if s.alt else [0]; T,W=[],[]
        for i in ii:
            q=slice_(S,i,1e-60); T.append(i*S['D']-np.log(q['RC'])); sp=CubicSpline(q['xi'],q['h']); W.append(sp(np.minimum(G.xi,q['xi'][-1]),1))
        T,W=np.array(T),np.array(W); s.t0=T[0]
        if s.alt: s.wt=CubicSpline(np.r_[T-s.H,T,T+s.H],np.r_[-W,W,-W])
        else: s.wt=lambda t:W[0]
        N=G.N; s.x,s.e=G.x,G.e; x=np.where(G.x>0,G.x,1)
        s.C=np.vstack([np.zeros(N),np.cumsum(G.I.toarray(),0)]); s.D=G.D.toarray()
        s.E1=(s.C*s.x)/x[:,None]**2; s.E1[0]=0; s.E1[0,0]=.5                     # theta/x from w
        q=np.exp(-d); Tl=np.zeros((N,N)); Iw=G.Iw.toarray(); Tl[-1,-1]=1
        for i in range(N-2,-1,-1): Tl[i]=q*Tl[i+1]+Iw[i]                             # e^xi int_xi^inf f e^-xi'
        s.T=Tl; s.xs=x
    def co(s,t):
        w=s.wt(t); x,e=s.x,s.e; tx=s.E1@w; th=x*tx; g=np.exp(s.C@(tx*th*e)); q=s.C@(g*th*th*e)/s.xs**2; q[0]=0   # q=m-type integral /x
        gb=g-q*x; m=q*x/gb; mx=q/gb; R=s.T@mx; gam=np.exp(-e*R); rho=-np.expm1(-e*R)/e; p=gam*mx
        px=gam*(1/gb)*np.r_[0,(q[1:]/x[1:])]; px[0]=gam[0]*tx[0]**2/3*1.                # p/x ; limit m/x^2 -> tx^2/3
        return dict(w=w,tx=tx,th=th,g=g,gb=gb,m=m,mx=mx,gam=gam,rho=rho,p=p,px=px,a=m[-1])
    def L(s,t,beta=0.,eps=1.,parts=False):
        c=s.co(t); x,e=s.x,s.e; r1=(1-c['rho'])[:,None]; tq=s.E1; thd=x[:,None]*tq
        dpx=s.D@c['px']; f=np.exp(-beta*s.G.xi)
        A=r1*(s.D-beta*np.eye(s.G.N))+np.diag(2*c['p']-c['rho'])
        B=(x**2*dpx)[:,None]*tq
        Gd=s.C@((2*c['tx']*e)[:,None]*thd); lgb=s.C@((e*c['g'])[:,None]*Gd)/(s.xs*c['gb'])[:,None]; lgb[0]=0
        mdx=(1+c['m'])[:,None]*(Gd-lgb)/s.xs[:,None]; mdx[0]=0; Rd=s.T@mdx; gd=-(e*c['gam'])[:,None]*Rd; rd=c['gam'][:,None]*Rd
        pd=gd*c['mx'][:,None]+c['gam'][:,None]*mdx
        M=s.D@(c['th'][:,None]*pd-c['w'][:,None]*rd)
        B=B*f/f[:,None]; M=M*f/f[:,None]
        return (A,B,M,c) if parts else A+B+eps*M
    def map(s,beta=0.,eps=(1.,),cfl=.8,t0=None,nH=1,local=True):
        """list of half period maps (with reflection) for the values eps. local=False drops the nonlocal part of L0 also"""
        n=int(np.ceil(s.H/(cfl*s.d))); dt=s.H/n; t0=s.t0 if t0 is None else t0; I=np.eye(s.G.N); P=[I.copy() for _ in eps]
        ge=lambda t:(lambda q:(q[0]+(q[1] if local else 0),q[2]))(s.L(t,beta,parts=True)); l0=ge(t0)
        for k in range(n):
            lm=ge(t0+(k+.5)*dt); l1=ge(t0+(k+1)*dt)
            for j,ep in enumerate(eps):
                a,b,c=l0[0]+ep*l0[1],lm[0]+ep*lm[1],l1[0]+ep*l1[1]; Y=P[j]; k1=a@Y; k2=b@(Y+dt/2*k1); k3=b@(Y+dt/2*k2); k4=c@(Y+dt*k3); P[j]=Y+dt/6*(k1+2*k2+2*k3+k4)
            l0=l1
        return [(-p if s.alt else p) for p in P]
    def amean(s,n=48): return np.mean([s.co(s.t0+k*s.H/n)['a'] for k in range(n)])
def thr(n=480): c=np.load(FB+'/examples/thr_center480.npy'); assert len(c)==480; return c if n==480 else np.real(np.fft.irfft(np.fft.rfft(c),n)*n/480)
def rates(P,H,k=6): z=np.linalg.eigvals(P); z=z[np.argsort(-abs(z))][:k]; return np.round(np.log(z.astype(complex))/H,4),z
if __name__=='__main__':
    import time
    c=thr(); 
    for d,X in ((.1,12),(.05,12),(.05,16)):
        t=time.time(); b=Bg(c,P0,X=X,d=d)
        if d==.1: # check generator against the complex step of the nonlinear code
            G=b.G; h=G.cum(b.wt(b.t0)); E=G.cum(np.exp(-(G.xi-1.5)**2)); r=G.D@(G.rhs(h+1e-30j*E)[0].imag*1e30); print('generator check',abs(b.L(b.t0)@(np.exp(-(G.xi-1.5)**2))-r)[:80].max(),abs(r).max())
        for be in (0.,.3,.6):
            for q,e in zip(b.map(be,(0.,1.)),(0,1)): print(d,X,'beta',be,'eps',e,rates(q,b.H,7)[0],flush=True)
        print('<a>',b.amean(),'time',time.time()-t,flush=True)
