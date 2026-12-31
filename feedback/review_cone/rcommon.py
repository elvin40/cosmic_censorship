"""Referee's own construction. Quotient by translation = mean-zero dh on [0,1] (dphi(1)=int dh dx=0): P0 f = Pf - (int Pf) h_u/phi_u(1).
Two discretizations of P: spectral (library flow, nested mean-zero polynomial spaces) and rays (own code, grid functions, no polynomial truncation)."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4')
H0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H0+'/../delay_direction',H0+'/..',H0+'/../smooth_case']; sys.dont_write_bytecode=True
import lib
if os.environ.get('BGDIR'): lib.HERE=os.environ['BGDIR']
from spectrum import *
TAGS=('200_0.35_3.0','200_0.6_3.5'); TX=(4.7562,4.2451)
TS=np.geomspace(20,20000,300)
def hu_(o,h): b,g,gb=o.geo(h); return .5*gb*(o.D@h)+.5*o.x*(o.B@g)*b       # d_u h at fixed r, units r_C=1
def legendre(x,n): return np.polynomial.legendre.legvander(2*x-1,n-1)[:,1:]*np.sqrt(2*np.arange(1,n)+1)   # orthonormal, mean zero, degree 1..n-1
def spectral(B,S,T,M,length=HE,sign=-1,**k):
    P,C,h,R,u,Tb=hmap(B,S,T,M,length=length,sign=sign,**k); return dict(P=P,o=C.o,h=h,T=Tb,C=C,R=R,u=u)
class Spec:
    """L2-orthonormal coordinates; image norm by Gauss quadrature, not projected"""
    def __init__(s,K,n,nq=300):
        o=K['o']; y,w=np.polynomial.legendre.leggauss(nq); s.y=(y+1)/2; s.w=w/2; s.Ev=o.ev(np.eye(o.N),s.y); hu=hu_(o,K['h']); one=o.A[-1]; s.hu=hu; s.o=o
        s.Q=np.eye(o.N)-np.outer(hu,one)/(one@hu); s.Z=legendre(o.x,n); s.P0=s.Q@K['P']; s.PZ=np.sqrt(s.w)[:,None]*(s.Ev@(s.P0@s.Z)); s.sZ=np.sqrt(s.w)[:,None]*(s.Ev@s.Z); s.x0=np.sqrt(s.w)*(s.Ev@(s.Q@K['h'])); s.K=K
    def ell(s,x1):   # gV(x1)= x1 pu Phi(x1) - int_0^x1 2 (pu+s pux) Phi ds, Phi=int dh   (integrated by parts: bounded on L2)
        o=s.o; pu=o.A@s.hu; e=o.ev(np.eye(o.N),x1)[0]; row=x1*(e@pu)*(e@o.J)-2*(e@o.J)@(s.hu[:,None]*o.J); return row
    def data(s,x1=.45): r=s.ell(x1); c=r@s.Q@s.K['h']; return (r@s.Z)/c,(r@s.P0@s.Z)/c
def forms(l,lp,G0,G1,n2,gam): return np.outer(l,l)-G0/(gam*n2),np.outer(lp,lp)-G1/(gam*n2)
def marg(q0,q1,ts=TS):
    nm=abs(np.linalg.eigvalsh(q0)).max(); m=np.array([np.linalg.eigvalsh(q1-t*q0)[0]/(t*nm) for t in ts]); ok=ts[m>0]; i=m.argmax(); return m[i],ts[i],(ok[0],ok[-1]) if len(ok) else (0,0),nm
def spec_margin(K,n,gam=1.5,x1=.45):
    s=Spec(K,n); l,lp=s.data(x1); q=forms(l,lp,s.sZ.T@s.sZ,s.PZ.T@s.PZ,s.x0@s.x0,gam); return marg(*q)+(s,l,lp,q)
def rays(K,B,N,sign=-1,Tlen=HE,grade=1.0):
    """f on ingoing rays x_i(tau): df/dtau=(g-gb)/(2x)(f-dphi)+dgb h_x/2+(dg-dgb)b/2, dx/dtau=(x gb(1)-gb)/2; trapezoid integrals; identity as start data."""
    C,h0,R0,u0,Tb=K['C'],K['h'],K['R'],K['u'],K['T']; o=C.o; out=march(C,h0,R0,u0,Tb+Tlen,store=1,trim=False)[1]; t=np.array([-np.log(B.us-s[0]) for s in out]); 
    n=len(out)-1; n-=n%2; X=(np.arange(1,N+1)/N)**grade; f=np.eye(N); lo=0; x=X.copy()
    co=[]
    for s in out: b,g,gb=o.geo(s[3-1]); co.append(np.array([o.C@v for v in (g,gb,b,o.D@s[2])])); 
    kk=np.arange(o.N)
    def cum(x,v,v0): d=np.diff(x)[:,None]; return np.vstack([x[0]*(v[:1]+v0)/2,x[0]*(v[:1]+v0)/2+np.cumsum(d*(v[1:]+v[:-1])/2,axis=0)])
    def F(i,x,f):
        y=np.maximum(x,1e-9); g,gb,b,hx=co[i]@np.cos(np.outer(np.arccos(np.clip(2*y-1,-1,1)),kk)).T; g1=co[i][1].sum(); Y=y[:,None]
        dp=cum(y,f,f[:1])/Y; dg=g[:,None]*cum(y,2*b[:,None]*(f-dp),0); dgb=cum(y,dg,0)/Y
        return (x*g1-gb)/2,((g-gb)/(2*y))[:,None]*(f-dp)+dgb*hx[:,None]/2+(dg-dgb)*b[:,None]/2
    def dtau(i): return np.log(out[i][1]/out[i+1][1])   # unused
    M=o.N; i=0; end=np.searchsorted(t,Tb+Tlen)
    def st(i): g1=co[i][1].sum(); return min(12./M**2,1.2/M/o.geo(out[i][2])[2][-1])
    dts=[st(i) for i in range(len(out)-1)]
    while i+2<=len(out)-1:
        dt=dts[i]+dts[i+1]
        frac=1.
        if t[i+2]>Tb+Tlen: break
        a1,k1=F(i,x,f); a2,k2=F(i+1,x+dt/2*a1,f+dt/2*k1); a3,k3=F(i+1,x+dt/2*a2,f+dt/2*k2); a4,k4=F(i+2,x+dt*a3,f+dt*k3)
        x=x+dt/6*(a1+2*a2+2*a3+a4); f=f+dt/6*(k1+2*k2+2*k3+k4); q=(x<=1e-6).sum(); x=x[q:]; f=f[q:]; lo+=q; i+=2
    # last partial step: linear interpolation in T inside one double step
    dt=dts[i]+(dts[i+1] if i+1<len(dts) else dts[i]); th=(Tb+Tlen-t[i])/((t[i+1]-t[i])/dts[i]); a1,k1=F(i,x,f); a2,k2=F(i,x+th/2*a1,f+th/2*k1); x=x+th*a2; f=f+th*k2
    q=(x<=1e-6).sum(); return X,x[q:],sign*f[q:],lo+q
def mass(x):                                    # P1 mass matrix on nodes x, constant on [0,x_1]
    d=np.diff(x); M=np.zeros((len(x),)*2); i=np.arange(len(x)-1); M[0,0]=x[0]; M[i,i]+=d/3; M[i+1,i+1]+=d/3; M[i,i+1]+=d/6; M[i+1,i]+=d/6; return M
def ray_forms(K,B,N,gam=1.5,x1=.45,**k):
    o,h=K['o'],K['h']; X,x,Pr,lo=rays(K,B,N,**k); M0,M1=mass(X),mass(x); hu=hu_(o,h); E0,E1=o.ev(np.eye(o.N),X),o.ev(np.eye(o.N),x); m0=M0.sum(0); m1=M1.sum(0); c=o.A[-1]@hu
    P0=Pr-np.outer(E1@hu/(m1@(E1@hu)),m1@Pr); hq=h-hu*(o.A[-1]@h)/c; s=Spec(K,4); row=s.ell(x1); cc=row@hq
    pu=o.A@hu; ev=lambda v,z:o.ev(v,z)
    def ell(z,W):                                # V(x1)*g from piecewise linear data
        fine=np.linspace(0,x1,2001); I=np.vstack([z[0]*W[:1],z[0]*W[:1]+np.cumsum(np.diff(z)[:,None]*(W[1:]+W[:-1])/2,axis=0)]); zz=np.r_[0,z]; I=np.vstack([0*W[:1],I]); j=np.clip(np.searchsorted(zz,fine)-1,0,len(z)-1); th=((fine-zz[j])/(zz[j+1]-zz[j]))[:,None]
        Ph=(1-th)*I[j]+th*I[j+1]; w=np.full(2001,x1/2000); w[[0,-1]]/=2; return (x1*ev(pu,x1)[0]*Ph[-1]-2*(w*ev(hu,fine))@Ph)/cc
    l,lp=ell(X,np.eye(N)),ell(x,P0); L=np.linalg.cholesky(M0); Li=np.linalg.inv(L); u=Li@m0; u/=np.linalg.norm(u); N0=np.linalg.svd(u[None])[2][1:].T; Y=Li.T@N0      # orthonormal, mean zero
    M1h=np.linalg.cholesky(M1).T; PY=M1h@(P0@Y); x0=hq; n2=np.sum(s.w*(s.Ev@hq)**2); return dict(Y=Y,l=l@Y,lp=lp@Y,PY=PY,n2=n2,X=X,x=x,lo=lo,q=forms(l@Y,lp@Y,np.eye(N-1),PY.T@PY,n2,gam),P0=P0,x0c=Y.T@M0@(E0@hq))
