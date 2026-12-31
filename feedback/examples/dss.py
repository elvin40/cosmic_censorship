"""Global collocation Newton solver for echoing interiors that are analytic at the center and at the past cone C.
x=r/r_C(t), t=-log r_C(u). Bondi form, spacetime dimension D, N=D-2 (N real, N>1):
 b=theta/x, theta=h-phi, phi=(N/2)x^{-N/2} int y^{N/2-1}h, log g=int x b^2, gb=(N-1)x^{1-N} int y^{N-2} g
 h_t = (gb/gb1 - x) h_x + ((N-1)(g-gb)+(N/2-1)gb) b/gb1 ,  gb1=gb(x=1).   N=2: h_t=(gam-x)h_x+(g-gb)theta/(x gb1).
Classes: 'alt' h(t+P/2)=-h(t);  'per' h=kap*t+H, H periodic (kap unknown, mean of H fixed).
Representation: polynomials in x on [0,1] (so only solutions smooth at C are representable), Fourier in t. Unknown: h at nodes, om=1/P (,kap)."""
import numpy as np
from scipy.special import roots_jacobi
class X:
    def __init__(s,nx,N=2.):
        s.nx,s.N=nx,N; k=np.arange(nx); s.c=np.cos(np.pi*k[::-1]/(nx-1)); s.x=x=(1+s.c)/2; V=np.cos(np.outer(np.arccos(s.c),k)); s.Vi=np.linalg.inv(V)
        w=np.ones(nx); w[0]=w[-1]=.5; w=w*(-1.)**k; d=x[:,None]-x+np.eye(nx); s.D=w/w[:,None]/d; np.fill_diagonal(s.D,0); np.fill_diagonal(s.D,-s.D.sum(1))
        s.B1=s.D@s.A(N/2)/(N/2); s.Am=s.A(N-1); s.B2=s.D@s.Am/(N-1); s.J=x[:,None]*s.A(1.)   # B_s f=(f-A_s f)/x
    def ev(s,y): return np.cos(np.outer(np.arccos(np.clip(2*np.asarray(y)-1,-1,1)),np.arange(s.nx)))@s.Vi
    def A(s,p):                                   # p x^{-p} int_0^x y^{p-1} f
        q,w=roots_jacobi(s.nx,0,p-1); q=(1+q)/2; w=w/w.sum(); return np.einsum('q,iqj->ij',w,np.array([s.ev(xx*q) for xx in s.x]))
def geo(o,h):
    b=h@o.B1.T; g=np.exp((o.x*b*b)@o.J.T); gb=g@o.Am.T; return b,g,gb
def rhs(o,h,jac=False):
    """h (nt,nx) -> h_t (nt,nx), and L (nt,nx,nx)"""
    N,x=o.N,o.x; b,g,gb=geo(o,h); hx=h@o.D.T; g1=gb[:,-1:]; S=(N-1)*x*(g@o.B2.T)+(N/2-1)*gb; F=(gb/g1-x)*hx+S*b/g1
    if not jac: return F
    dg=g[:,:,None]*(o.J@((2*x*b)[:,:,None]*o.B1)); dgb=o.Am@dg; d1=dgb[:,-1:,:]/g1[:,:,None]; dS=(N-1)*x[:,None]*(o.B2@dg)+(N/2-1)*dgb
    L=(gb/g1-x)[:,:,None]*o.D+(hx/g1)[:,:,None]*dgb-(gb/g1*hx+S*b/g1)[:,:,None]*d1+(b/g1)[:,:,None]*dS+(S/g1)[:,:,None]*o.B1
    return F,L
def dtau(nt,alt):
    """d/dtau, tau=t/P; nodes: alt: nt on half a period, else nt (odd) on a period"""
    n=2*nt if alt else nt; k=np.fft.fftfreq(n,1/n); k[abs(k)==n/2]=0; D=np.real(np.fft.ifft(2j*np.pi*k[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0)); return D[:nt,:nt]-D[:nt,nt:] if alt else D
class Prob:
    def __init__(s,nt,nx,N=2.,alt=True): s.nt,s.nx,s.alt=nt,nx,alt; s.o=X(nx,N); s.Dt=dtau(nt,alt); s.n=nt*nx; s.DD=np.kron(s.Dt,np.eye(nx))
    def pack(s,h,om,kap=0.): return np.r_[h.ravel(),om] if s.alt else np.r_[h.ravel(),om,kap]
    def F(s,u,jac=False):
        h=u[:s.n].reshape(s.nt,s.nx); om=u[s.n]; r=rhs(s.o,h,jac); f=r[0] if jac else r; ht=s.Dt@h; R=om*ht-f
        if not s.alt: R=R+u[s.n+1]
        if not jac: return R.ravel()
        J=np.zeros((s.n+len(u)-s.n,len(u))); J[:s.n,:s.n]=om*s.DD
        for i in range(s.nt): q=slice(i*s.nx,(i+1)*s.nx); J[q,q]-=r[1][i]
        J[:s.n,s.n]=ht.ravel()
        J[s.n,:s.n]=ht.ravel()/max(np.linalg.norm(ht),1e-12)       # phase condition: step orthogonal to d/dt
        if not s.alt: J[:s.n,s.n+1]=1; J[s.n+1,:s.n]=1/s.n
        return R.ravel(),J
    def newton(s,u,it=60,tol=1e-11,verb=False,defl=None,omr=(.02,4.),stall=12):
        """damped Newton (backtracking on |F|); returns u,|F|_inf,converged"""
        u=u.copy(); best=np.inf; ns=0; w=1/np.sqrt(s.n)
        with np.errstate(all='ignore'):
            for i in range(it):
                R,J=s.F(u,True); r=np.linalg.norm(R)*w
                if verb: print(i,'%.3e'%r,'P %.6f'%(1/u[s.n]),'amp %.4f'%np.ptp(u[:s.n]))
                if r<tol: return u,abs(R).max(),True
                if not np.isfinite(r): return u,np.inf,False
                try: d=-np.linalg.solve(J,np.r_[R,np.zeros(len(u)-s.n)])
                except np.linalg.LinAlgError: return u,r,False
                if defl is not None: m,gm=defl(s,u); q=gm@d; d=d/(1-q) if abs(1-q)>1e-3 else d
                a=min(1.,.5*np.ptp(u[:s.n])/max(1e-300,np.abs(d[:s.n]).max())*2,.3*abs(u[s.n])/max(1e-300,abs(d[s.n]))); ok=False
                m0=m if defl is not None else 1.
                for _ in range(10):
                    v=u+a*d; rv=np.linalg.norm(s.F(v))*w*(defl(s,v)[0] if defl is not None else 1.)
                    if rv<(1-.1*a)*r*m0: ok=True; break
                    a/=2
                if not ok: return u,r,False
                u=v
                if not omr[0]<u[s.n]<omr[1] or np.ptp(u[:s.n])<1e-3: return u,r,False
                ns=ns+1 if rv>.7*best else 0; best=min(best,rv)
                if ns>stall: return u,r,False
        return u,r,False
def resample(p,u,q):
    """solution of problem p on the grid of q (same class)"""
    h=u[:p.n].reshape(p.nt,p.nx)@p.o.ev(q.o.x).T; f=np.r_[h,-h] if p.alt else h; n=len(f); m=2*q.nt if q.alt else q.nt; c=np.fft.fft(f,axis=0)/n; C=np.zeros((m,q.nx),complex); K=(min(n,m)-1)//2
    C[:K+1]=c[:K+1]; C[-K:]=c[-K:]; return np.r_[np.real(np.fft.ifft(C,axis=0)*m)[:q.nt].ravel(),u[p.n:]]
def floquet(p,u,sub=1):
    """multipliers of the linearized (half-)period map, polynomials in x; rates per t. alt: map followed by h->-h. Exponential midpoint of order 4 in t."""
    from scipy.linalg import expm
    P=1/u[p.n]; T=P/2 if p.alt else P; m=p.nt*4*sub; nt2=m; n=p.nt; f=u[:p.n].reshape(p.nt,p.nx); full=np.r_[f,-f] if p.alt else f; nn=len(full); c=np.fft.fft(full,axis=0)/nn; k=np.fft.fftfreq(nn,1/nn)
    M=np.eye(p.nx); dt=T/m; s3=np.sqrt(3)/6; q=(2*np.pi/P)
    for i in range(m):
        t=np.array([i+.5-s3,i+.5+s3])*dt; h=np.real(np.exp(1j*q*np.outer(t,k))@c); _,L=rhs(p.o,h,True); M=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1]))@M
    w=np.linalg.eigvals(-M if p.alt else M); w=w[np.argsort(-abs(w))]; return w,np.log(abs(w))/T
def info(p,u):
    h=u[:p.n].reshape(p.nt,p.nx); b,g,gb=geo(p.o,h); f=np.r_[h,-h] if p.alt else h; c=abs(np.fft.fft(f,axis=0)).max(1); K=len(f)//2; cx=abs(h@p.o.Vi.T).max(0)
    return dict(P=1/u[p.n],a=((g/gb)[:,-1]*(p.o.N-1)-(p.o.N-1)).mean(),mu=(1-gb/g).max(),amp=np.ptp(h[:,0]) if not p.alt else 2*abs(h[:,0]).max(),kap=0. if p.alt else u[p.n+1],tail_t=c[max(1,K-4):K].max()/c.max(),tail_x=cx[-3:].max()/cx.max())
