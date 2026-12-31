"""Shared. Quotient norms: N_q(f)=min_s N(f+s*translation). Own implementation of the cone test (not the author's `blocks`), any weight, any axis."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4'); sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../structural_cone',H+'/../cone_search',H+'/../smooth_case']
from base import *; import scipy.linalg as sl
from css576 import guess,newton
KS=(1/3,.5761319757,.6968790018,.7655895725,.8093510178,.8395110413,.8615061528,.8782358640)
y_,w_=np.polynomial.legendre.leggauss(300); YQ,WQ=(y_+1)/2,w_/2
def omega(y):                                   # closed quadrature: int_0^xi K; K=y int_y^1 thbar dx/x
    X=np.linspace(0,45,90001); x=-np.expm1(-X); f=np.r_[.5,(X[1:]/x[1:]-1)*np.exp(-X[1:])/x[1:]]; I=np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(X))]; K=x*(I[-1]-I); O=np.r_[0,np.cumsum((K[1:]+K[:-1])/2*np.diff(X))]; assert abs(O[-1]-1)<1e-5
    return np.interp(-np.log1p(-y),X,O)
OM=omega(YQ); W=(1-YQ)*OM
def hu_(o,h): b,g,gb=o.geo(h); return .5*gb*(o.D@h)+.5*o.x*(o.B@g)*b
def css(k2,M=64):
    o=Ops(M); h,r,d=newton(o,guess(k2,o)); k,a,Kg=lin(o,h,np.eye(M),(1,1,1)); return o,h-h[0],Kg/(-a),r
def factor(o,w):                                # rows S with |S f|^2=N(f)
    return np.sqrt(np.maximum(WQ*w,0))[:,None]*(o.ev(np.eye(o.N),YQ)@o.D)
def rm(S,u,F): v=S@u; v=v/np.linalg.norm(v); X=S@F; return X-np.outer(v,v@X)
def setup(o,P,h0,h1,deg,w=W,a0=None,a1=None,quot=True):
    """coordinates orthonormal in N_q on polynomials of degree<=deg; returns start axis a, image functional l, image matrix Y (columns = images in l2)"""
    S=factor(o,w); a0=h0 if a0 is None else a0; a1=h1 if a1 is None else a1
    V=np.polynomial.chebyshev.chebvander(2*o.x-1,deg)[:,1:]
    if quot: u0=hu_(o,h0); q0=S@u0; V=V-np.outer(u0,q0@(S@V)/(q0@q0))      # data orthogonal to translation BEFORE the flow; otherwise the background error of P(translation) is amplified
    R0=(lambda F:rm(S,hu_(o,h0),F)) if quot else (lambda F:S@F); R1=(lambda F:rm(S,hu_(o,h1),F)) if quot else (lambda F:S@F)
    U,s,Vt=np.linalg.svd(R0(V),full_matrices=False); k=s>1e-6*s[0]; Z=V@Vt[k].T/s[k]; X=U[:,k]
    a=X.T@R0(a0[:,None])[:,0]; a/=np.linalg.norm(a); Y=R1(P@Z); e=R1(a1[:,None])[:,0]; e/=np.linalg.norm(e); return a,e@Y,Y,X,e
def cone(a,l,Y,cs,ts):
    G=Y.T@Y; I=np.eye(len(a)); aa=np.outer(a,a); ll=np.outer(l,l); r=[]
    for c in cs:
        m=np.array([np.linalg.eigvalsh(ll-c*c*G-t*(aa-c*c*I))[0]/t for t in ts]); r.append((m.max(),c,ts[m.argmax()],ts[m>0].max() if (m>0).any() else 0))
    return r
def text(r,H=HE):
    b=max(r); ok=[q for q in r if q[0]>0]; return 'margin %+.4f at c=%.2f'%b[:2]+(' c in [%.2f,%.2f] forced rate %.3f'%(ok[0][1],ok[-1][1],np.log(max(q[3] for q in ok))/2/H) if ok else ' none')
