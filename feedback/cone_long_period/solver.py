"""Echoing solutions h(t+H)=sg*h(t)(+c0) as a boundary value problem in time for the evolution on 0<=x<=1.
x: Chebyshev elements in asinh(x/eps) (ladder/full.py, class S, X1=1). t: Radau IIA collocation with q stages on N elements with boundaries sb in sigma=t/H; every element is condensed to its step map Phi_i.
The cyclic system is solved by structured orthogonal reduction (stable when growing and decaying modes are both present). No centered time differences: they have false modes that alternate in sign in time.
State file: npz with h (N,q+1,nx) (start value and stages), H, ne, k, eps, q."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np, time, resource; from scipy.linalg import qr,solve_triangular
D0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D0+'/../ladder']; import full
rss=lambda:resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20
def radau(q):
    P=np.polynomial.legendre.Legendre; p=P.basis(q-1)-P.basis(q); c=np.sort((p.roots().real+1)/2); c[-1]=1.                     # right Radau points
    V=c[:,None]**np.arange(q); return c,(c[:,None]**np.arange(1,q+1)/np.arange(1,q+1))@np.linalg.inv(V)
def lag(c,x):
    c=np.asarray(c); return np.array([np.prod([(x-b)/(a-b) for b in c if b!=a],axis=0) for a in c]).T                          # (len(x),len(c))
class S2(full.S):
    """full.S with X1=1 and arbitrary element boundaries br in y=asinh(x/eps), br[0]=0, br[-1]=asinh(1/eps)"""
    def __init__(s,k,eps,br):
        s.k,s.eps,s.X1,s.br=k,eps,1.,np.array(br); s.br[-1]=np.arcsinh(1/eps); s.ne=ne=len(br)-1; s.nx=nx=ne*(k-1)+1; z=(1-np.cos(np.pi*np.arange(k)/(k-1)))/2; w=np.ones(k); w[0]=w[-1]=.5; s.bw=w*(-1.)**np.arange(k); s.z=z
        d=z[:,None]-z+np.eye(k); D=s.bw/s.bw[:,None]/d; np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1)); q,g=np.polynomial.legendre.leggauss(k); q=(1+q)/2; g=g/2; Z=np.zeros((nx,nx)); s.D,s.DL,s.I=Z.copy(),Z.copy(),Z.copy(); y=np.zeros(nx); acc=np.zeros(nx)
        for e in range(ne):
            i0=e*(k-1); sl=slice(i0,i0+k); L=s.br[e+1]-s.br[e]; y[sl]=s.br[e]+L*z; De=D/L/(eps*np.cosh(y[sl]))[:,None]; s.D[sl,:]=0; s.D[sl,sl]=De; s.DL[i0+1:i0+k,sl]=De[1:]
            for m in range(1,k): r=acc.copy(); r[sl]+=(g*z[m]*L*eps*np.cosh(s.br[e]+L*z[m]*q))@s.ev1(z[m]*q); s.I[i0+m]=r
            acc=s.I[i0+k-1].copy()
        s.x=x=eps*np.sinh(y); x[0]=0; x[-1]=1; s.xi=np.r_[0,1/x[1:]]; s.A=s.I*s.xi[:,None]; s.A[0,0]=1; s.eC=np.eye(nx)[-1]; s.AC=s.I[-1].copy(); s.I1=s.I-s.AC; s.DL[0]=s.D[0]
    def ev(s,x):
        y=np.arcsinh(np.atleast_1d(x)/s.eps); e=np.clip(np.searchsorted(s.br,y,side='right')-1,0,s.ne-1); o=np.zeros((len(y),s.nx)); k=s.k
        for i in range(len(y)): o[i,e[i]*(k-1):e[i]*(k-1)+k]=s.ev1((y[i]-s.br[e[i]])/(s.br[e[i]+1]-s.br[e[i]]))[0]
        return o
class Sol:
    def __init__(s,ne,k,eps,N,q=4,sb=None,br=None): s.o=full.S(9,ne,k,eps,X1=1.) if br is None else S2(k,eps,br); s.br=br; s.ne,s.k,s.eps,s.N,s.q=ne,k,eps,N,q; s.nx=s.o.nx; s.x=s.o.x; s.c,s.a=radau(q); s.cc=np.r_[0,s.c]; s.sb=np.arange(N+1)/N if sb is None else np.asarray(sb); s.ds=np.diff(s.sb); assert len(s.ds)==N
    def save(s,f,h,H,sg=-1.): np.savez(f+'.tmp.npz',h=h,H=H,ne=s.ne,k=s.k,eps=s.eps,q=s.q,sb=s.sb,sg=sg,**({} if s.br is None else dict(br=s.o.br))); os.replace(f+'.tmp.npz',f+'.npz')
    def at(s,h,sig):
        """h at sigma=t/H in [0,1]"""
        sig=np.atleast_1d(sig); e=np.clip(np.searchsorted(s.sb,sig,side='right')-1,0,s.N-1); return np.einsum('ij,ijk->ik',lag(s.cc,(sig-s.sb[e])/s.ds[e]),h[e])
    def sig(s): return (s.sb[:-1,None]+s.ds[:,None]*s.cc).ravel()
    def interp_to(s,h,n):
        """transfer to grid object n"""
        E=s.o.ev(np.minimum(n.x,1.)); sig=n.sig(); return (s.at(h,sig)@E.T).reshape(n.N,n.q+1,n.nx)
    def check(s,h,H):
        """residual h_t-f off the collocation points: (time) between stages on the same x grid; (x) field interpolated to a finer x grid at the stages, max over all and max of the last mode of h per element in x and t"""
        u=np.array([.35,.8]); V=np.arange(s.q+1); dl=np.linalg.inv(s.cc[:,None]**V); L=(u[:,None]**V)@dl; Ld=(V*u[:,None]**np.maximum(V-1,0))@dl; rt=0
        f=full.S(9,s.ne,s.k+5,s.eps*.9,X1=1.) if s.br is None else S2(s.k+4,s.eps,(lambda b:np.r_[0,.5*(b[1:]+b[:-1]),b[-1]])(s.o.br)); Ev=s.o.ev(f.x); rx=0; c2=s.c[:,None]; L2=(s.c[:,None]**V)@dl; L2d=(V*s.c[:,None]**np.maximum(V-1,0))@dl
        for i in range(s.N):
            rt=max(rt,abs(Ld@h[i]/(H*s.ds[i])-s.o.rhs(L@h[i])).max()); w=h[i]@Ev.T; rx=max(rx,abs(L2d@w/(H*s.ds[i])-f.rhs(L2@w)).max())
        Vi=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.o.z-1),np.arange(s.k)))); tl=max(abs(h[:,1:,e*(s.k-1):e*(s.k-1)+s.k]@Vi.T[:,-2:]).max() for e in range(s.ne)); return dict(rt=rt,rx=rx,tail=tl)
    def cone(s,h,H):
        """a on C, mean, flux relation (not imposed): (1/(1+a))' = (1+F^2)/(1+a)-1, F=mean of h_t"""
        hh=h[:,1:].reshape(-1,s.nx); th,G,B=s.o.fields(hh); a=G[:,-1]-1; F=s.o.rhs(hh)@s.o.A[-1]; w=(s.ds[:,None]*s.a[-1]).ravel(); V=np.arange(s.q+1); dl=np.linalg.inv(s.cc[:,None]**V); y=1/(1+a); Y=np.c_[np.r_[y[-1],y[s.q-1:-1:s.q]],y.reshape(s.N,s.q)]
        yd=Y@((V*s.c[:,None]**np.maximum(V-1,0))@dl).T/(H*s.ds[:,None]); fl=yd.ravel()-((1+F**2)*y-1); return dict(a=a,am=a@w,flux=abs(fl).max(),B0=B[:,0])
def mesh(s,h,N,floor=.35,power=None):
    """new boundaries in sigma: equal distribution of (last time coefficient)^(1/(q+1)) with a floor"""
    V=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.cc-1),np.arange(s.q+1)))); e=np.maximum(abs(np.einsum('j,ijk->ik',V[-1],h)).max(1),1e-13)**(1/(s.q+1)); m=e/s.ds; m=np.maximum.reduce([m,np.roll(m,1)*.8,np.roll(m,-1)*.8]); m=np.maximum(m,floor*(m*s.ds).sum()); c=np.r_[0,np.cumsum(m*s.ds)]; r=np.interp(np.linspace(0,c[-1],N+1),c,s.sb); r[0],r[-1]=0,1; return r
def xmesh(s,h,ne,k,eps,floor=.3):
    """element boundaries in asinh(x/eps) for polynomials of k nodes: equal distribution of (last space coefficient)^(1/k) with a floor"""
    Vi=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.o.z-1),np.arange(s.k)))); t=np.array([abs(h[:,1:,e*(s.k-1):e*(s.k-1)+s.k]@Vi.T[:,-2:]).max() for e in range(s.ne)]); b=np.arcsinh(s.eps*np.sinh(s.o.br)/eps); L=np.diff(b); m=np.maximum(t,1e-14)**(1/s.k)/L; m=np.maximum.reduce([m,np.r_[m[1:],0]*.8,np.r_[0,m[:-1]]*.8]); m=np.maximum(m,floor*m.max()); c=np.r_[0,np.cumsum(m*L)]; r=np.interp(np.linspace(0,c[-1],ne+1),c,b); r[0],r[-1]=0,np.arcsinh(1/eps); return r
def load(f): z=np.load(f if f.endswith('.npz') else f+'.npz'); s=Sol(int(z['ne']),int(z['k']),float(z['eps']),len(z['h']),int(z['q']),z['sb'],z['br'] if 'br' in z.files else None); return s,z['h'],float(z['H'])
def from_ladder(nm,n):
    """start on grid n from a file of ladder/ (centered differences, C inside the grid)"""
    s0,h0,H0=full.load(D0+'/../ladder/%s.npz'%nm); from scipy.interpolate import make_interp_spline as mis; t=s0.t(H0)/H0; f=mis(np.r_[t-1,t,t+1,t+2],np.vstack([-h0,h0,-h0,h0]),k=7,axis=0); sig=n.sig(); return (f(sig)@s0.ev(n.x).T).reshape(n.N,n.q+1,n.nx),H0
def report(nm,s,h,H,sg=-1.): c,q=s.check(h,H),s.cone(h,H); T=2*H if sg<0 else H; print('%s nx %d (ne %d k %d eps %g) N %d q %d | P %.9f <a> %.9f P(1-<a>) %.9f | residual between time nodes %.1e, on finer x grid %.1e, flux relation %.1e | last x coefficient %.1e'%(nm,s.nx,s.ne,s.k,s.eps,s.N,s.q,T,q['am'],T*(1-q['am']),c['rt'],c['rx'],q['flux'],c['tail']),flush=True)
