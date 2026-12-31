"""Second-order (in h) response at arrival V=1 to a point source at (t=0,rho=p), minus flat: quadratic form in h,
Q_p(h)=int_0^1 dy (1-y)^-2 int_{max(y,p)}^1 dw w^-2 [ (h_w-h_y)^2 + 2 (h_y-m(0,w))(h_w-m(y,1)) ].  Smallest eigenvalue relative to a norm, on piecewise linear h."""
import numpy as np,scipy.linalg as sl
def form(p,n,M,xs=None):
    """nodes xs (n+1), h piecewise linear. quadrature Gauss in y and w pieces"""
    xs=np.linspace(0,1,n+1) if xs is None else xs
    N=len(xs);gx,gw=np.polynomial.legendre.leggauss(M);gx=(gx+1)/2;gw=gw/2
    def ev(x):  # hat functions at x
        k=np.clip(np.searchsorted(xs,x,'right')-1,0,N-2);t=(x-xs[k])/(xs[k+1]-xs[k]);E=np.zeros((len(x),N));i=np.arange(len(x));E[i,k]=1-t;E[i,k+1]=t;return E
    d=np.diff(xs)
    def prim(x): # int_0^x hats
        k=np.clip(np.searchsorted(xs,x,'right')-1,0,N-2);cum=np.zeros((N,N))
        for j in range(N-1): cum[j+1]=cum[j];cum[j+1,j]+=d[j]/2;cum[j+1,j+1]+=d[j]/2
        P=cum[k].copy();t=x-xs[k];i=np.arange(len(x));P[i,k]+=t-t*t/2/d[k];P[i,k+1]+=t*t/2/d[k];return P,cum[-1]
    A=np.zeros((N,N));br=np.unique(np.r_[xs,p])
    for a,b in zip(br[:-1],br[1:]):
        for u,wu in zip(gx,gw):
            y=a+(b-a)*u;lo=max(y,p);e=np.r_[lo,br[br>lo+1e-14]];w=(e[:-1,None]+np.diff(e)[:,None]*gx).ravel();W=(np.diff(e)[:,None]*gw).ravel()*wu*(b-a)/(1-y)**2/w**2
            hw=ev(w);hy=ev(np.array([y]))[0];Pw,_=prim(w);Py,tot=prim(np.array([y]));z=(tot-Py[0])/(1-y);m=Pw/w[:,None]
            g=hw-hy;x=hy-m;c=hw-z;A+=(g*W[:,None]).T@g+(x*W[:,None]).T@c+(c*W[:,None]).T@x
    return A,xs
def K2(xs):
    """flat K2 form for normalization"""
    A,_=form_k2(xs);return A
def norm(xs):   # int h'^2 ... H = int x(1-x) h'^2 (scale-invariant weight)
    N=len(xs);A=np.zeros((N,N))
    for j in range(N-1):
        d=xs[j+1]-xs[j];c=(xs[j]+xs[j+1])/2;q=c*(1-c)/d;A[j,j]+=q;A[j+1,j+1]+=q;A[j,j+1]-=q;A[j+1,j]-=q
    return A
if __name__=='__main__':
    n=40;xs=np.linspace(0,1,n+1)
    A,_=form(1e-3,n,4);h=xs;print('linear h, p->0:',h@A@h,'(expected about 0.1778)','constant:',np.abs(A@np.ones(n+1)).max())
    for p in (.002,.01,.05,.1,.2,.35,.5,.7,.85,.95):
        o=[]
        for n in (20,40,80):
            g=np.linspace(0,1,n+1);xs=np.sort(np.unique(np.r_[g**2*p,p+(1-p)*(1-(1-g)**1.5)])) if p<.99 else g
            A,_=form(p,0,4,xs);B=norm(xs);e,U=sl.eigh(A[1:,1:],B[1:,1:]);o.append(e[0])
        print('p=%.3f smallest eigenvalue / int x(1-x)h^2:'%p,np.round(o,6))
