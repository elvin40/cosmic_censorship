"""Two-sided shooting for smooth echoing interiors with h(t+H)=-h(t), H=P/2.
Fields on 0<=x<=1 (x=r/r_C): h, ph=(1/x)int h, G=g/gb1, B=gb/gb1 (gb1 = gb on C).  th=h-ph, M=G-B.
  x ph_x=th ; x B_x=M ; x G_x=G th^2 ; h_t=(B-x)h_x+M th/x
Center: free functions phc(t)=h(t,0), Nc(t)=G(t,0)=B(t,0). Power series in x, all orders fixed by phc, Nc.
Cone C: free function ph1(t)=ph(t,1). a=G-1 from the periodic solution of N'=(1+ph1'^2)N-1, N=1/(1+a); analytic power series in y=1-x:
  (d/dt-((k+1)a-k))h_k=known. Its unique antiperiodic solution is taken at EVERY order k, so the non-analytic branch (1-x)^e is zero by construction.
Unknowns: phc, ph1 (K odd harmonics each), Nc (K even harmonics with the mean), H.  Equations: h, ph, G, B agree on the line sg=xm. One of the four is redundant by the mass flux identity, so the system is overdetermined and is solved by Gauss-Newton.
Jacobian by complex step (exact)."""
import os; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('OPENBLAS_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4')
import numpy as np, scipy.linalg as sl
from scipy.integrate import DOP853
EPS=1e-40
def rm(A,X):                                            # real matrix times complex batch
    if not np.iscomplexobj(X): return A@X
    X=np.ascontiguousarray(X); return (A@X.view(float).reshape(X.shape[0],-1)).copy().view(complex).reshape(A.shape[0],-1)
def lines(bf,H,ns=48,nk=24,m=512,reps=30):
    """periodic lines X(tau,sg) with dX/dt=X-(1-sg)*B0(t,X): they move inward with (1-sg) times the light speed of the reference metric B0. sg=0 is C, sg=1 is the center. Returns Chebyshev coefficients in sg and Fourier coefficients in tau (even harmonics)."""
    c=np.cos(np.pi*np.arange(ns)[::-1]/(ns-1)); sg=(1+c)/2; X=1-sg; dt=H/m; T=[]
    f=lambda i2,X:X-(1-sg)*bf(i2,X)                       # i2 = index of tau on the grid j/(2m)
    for r in range(reps):
        for i in range(m,0,-1):
            k1=f(2*i,X);k2=f(2*i-1,X-dt/2*k1);k3=f(2*i-1,X-dt/2*k2);k4=f(2*i-2,X-dt*k3); X=X-dt/6*(k1+2*k2+2*k3+k4); X[0]=1.; X[-1]=0.
            if r==reps-1: T.append(X.copy())
    T=np.array(T[::-1]); C=np.fft.fft(T,axis=0)[:nk]/m; V=np.cos(np.outer(np.arccos(c),np.arange(ns))); return (np.linalg.inv(V)@C.T).T   # (nk, ns)
class Two:
    ptol=1e-8
    def __init__(s,K,nt=None,xm=.5,x0=.02,y0=.02,ln=None,ord0=14,ordC=14,rtol=1e-11):
        s.K=K; s.nt=nt=nt or 3*K; s.xm,s.x0,s.y0,s.o0,s.oC,s.rtol=xm,x0,y0,ord0,ordC,rtol
        s.tau=np.arange(nt)/nt; w=np.pi*np.arange(1,2*K,2); s.w=w; c=np.cos(np.outer(s.tau,w)); q=np.sin(np.outer(s.tau,w)); s.Od=np.c_[c,q]; s.dOd=np.c_[-q*w,c*w]
        v=2*np.pi*np.arange(0,K); s.Ev=np.c_[np.cos(np.outer(s.tau,v)),np.sin(np.outer(s.tau,v[1:]))]
        s.PO=s.Od.T*2/nt; s.D=s.dOd@s.PO; s.Pr=s.Od@s.PO                 # derivative in tau, projected on K odd harmonics
        s.PE=np.linalg.pinv(s.Ev); vv=np.r_[v,v[1:]]; dE=np.c_[-np.sin(np.outer(s.tau,v))*v,np.cos(np.outer(s.tau,v[1:]))*v[1:]]; s.DE=dE@s.PE
        s.setlines(ln) if ln is not None else None
        s.n=6*K; s.iA=slice(0,2*K); s.iN=slice(2*K,4*K-1); s.iB=slice(4*K-1,6*K-1)   # last unknown: H
    def setlines(s,ln):
        s.ln=ln; k=np.arange(len(ln)); E=np.exp(2j*np.pi*np.outer(s.tau,k)); w=np.where(k==0,1.,2.)[:,None]; cd=np.polynomial.chebyshev.chebder(ln,axis=1)*2
        s.Xc=np.real(E@(w*ln)); s.Xt=np.real(E@(w*ln*(2j*np.pi*k[:,None]))); s.Xs=np.real(E@(w*cd))
    def line(s,sg):
        T=np.cos(np.arccos(np.clip(2*sg-1,-1,1))*np.arange(s.Xc.shape[1])); return (s.Xc@T)[:,None],(s.Xt@T)[:,None],(s.Xs@T[:-1])[:,None]
    def center(s,A,N,H):
        o=s.o0; h=[A];ph=[A];G=[N];B=[N];th=[0*A];M=[0*A]
        for k in range(o):
            q=sum(th[i]*th[k+1-i] for i in range(1,k+1)) if k>=1 else 0*A      # (th^2)_{k+1}
            if k==0: qq=[]
            qq.append(q); hk=rm(s.D,h[k])/H+k*h[k]-sum((B[j]*(k-j+1)*h[k-j+1] for j in range(1,k+1)),0*A)-sum((M[i]*th[k+1-i] for i in range(1,k+1)),0*A)
            h.append(rm(s.Pr,hk/((k+1)*N))); ph.append(h[-1]/(k+2)); th.append(h[-1]-ph[-1]); G.append(sum(G[j]*qq[k-j] for j in range(k+1))/(k+1)); B.append(G[-1]/(k+2)); M.append(G[-1]-B[-1])
        return h,ph,G,B
    def cone(s,F,H,order=None):
        """series at C. For complex input the first order part is propagated with the real factorization."""
        o=order or s.oC; cx=np.iscomplexobj(F); I=np.eye(s.nt); re=lambda z:z.real if cx else z
        dp=rm(s.D,F)/H; H0=float(np.real(H).flat[0]) if np.ndim(H) else float(np.real(H))
        def solve(D,c,R):                                # (D/H-c) u=R ; c, H may carry a first order part
            S,T=(s.Od,s.PO) if D is s.D else (s.Ev,s.PE)     # Galerkin: u lies in the span of the K harmonics
            lu=sl.lu_factor(T@(D/H0-np.diag(re(c)[:,0]))@S); sv=lambda r:S@sl.lu_solve(lu,T@r); u=sv(re(R))
            if not cx: return u
            r1=R.imag+c.imag*u-(1/H).imag*(D@u); return u+1j*sv(r1)
        N=solve(s.DE,1+dp**2,-np.ones_like(F)); a=1/N-1; th0=solve(s.D,a,-dp)
        h=[F+th0];ph=[F];G=[1+a];B=[1+0*a];M=[a];th=[th0]; W=a*th0
        conv=lambda X,Y,k:sum(X[j]*Y[k-j] for j in range(k+1))
        for k in range(1,o+1):
            t2=conv(th,th,k-1) if k>1 else th0**2
            if k==1: T2=[t2]
            else: T2.append(t2)
            Q=sum(G[j]*T2[k-1-j] for j in range(k)); ph.append(((k-1)*ph[k-1]-th[k-1])/k); B.append(((k-1)*B[k-1]-M[k-1])/k); G.append(((k-1)*G[k-1]-Q)/k); M.append(G[k]-B[k])
            R=W+sum(M[j]*th[k-j] for j in range(1,k+1))-a*ph[k]-sum((B[j]*(k-j+1)*h[k-j+1] for j in range(2,k+1)),0*a)
            h.append(solve(s.D,(k+1)*a-k,R)); th.append(h[k]-ph[k]); W=W+conv(M,th,k)
        return h,ph,G,B,a
    def f(s,sg,Y,H):
        """d/dsg along the lines: field_t=(B-x+X_t)h_x+M th/x"""
        x,xt,xs=s.line(sg); h,ph,G,B=Y; th=h-ph; M=G-B; q=xs*th/x; return np.array([rm(s.Pr,xs*(rm(s.D,h)/H-M*th/x)/(B-x+xt/H)),q,G*th*q,xs*M/x])
    def march(s,Y,x0,x1,H,keep=False,log=None):
        """x0,x1 are values of q=1-sg. log='c': variable log q ; 'C': variable log(1-q)"""
        sh=Y.shape; X=(np.exp,lambda z:1-np.exp(z))[log=='C']; jac=(lambda z:np.exp(z),lambda z:-np.exp(z))[log=='C']; z0,z1=(np.log(x0),np.log(x1)) if log=='c' else (np.log(1-x0),np.log(1-x1))
        r=DOP853(lambda z,y:(-jac(z)*s.f(1-X(z),y.reshape(sh),H)).ravel(),z0,Y.ravel(),z1,rtol=s.rtol,atol=s.rtol); L=[(1-x0,Y.real.copy())] if keep else None; st=0
        if np.iscomplexobj(Y):                           # step control from the real base part only
            m=np.zeros(sh,bool); m[...,0]=True; m=m.ravel(); nc=sh[-1]
            def en(K_,h,sc,r=r,m=m):                     # base part at rtol; every perturbation column at relative tolerance ptol
                q=type('o',(),dict(E5=r.E5,E3=r.E3))(); n0=DOP853._estimate_error_norm(q,K_[:,m].real,h,s.rtol*(1+abs(r.y[m].real)))
                e=np.abs((r.E5@K_.imag))*abs(h)/EPS; y=abs(r.y.imag)/EPS; w=np.sqrt((y.reshape(-1,nc)**2).mean(0))+1e-3; return max(n0,(np.sqrt((e.reshape(-1,nc)**2).mean(0))/w).max()/s.ptol)
            r._estimate_error_norm=en
        while r.status=='running':
            r.step(); st+=1
            if r.status=='failed' or not np.isfinite(r.y).all() or st>20000: raise FloatingPointError('march')
            if keep: L.append((1-X(r.t),r.y.real.reshape(sh).copy()))
        s.steps=st; return (r.y.reshape(sh),L) if keep else r.y.reshape(sh)
    def split(s,u): return s.Od@u[s.iA],s.Ev@u[s.iN],s.Od@u[s.iB],u[-1]
    def left(s,A,N,H,**k): s.X0=s.line(1-s.x0)[0]; h,ph,G,B=s.center(A,N,H); p=lambda c:sum(z*s.X0**i for i,z in enumerate(c)); return s.march(np.array([p(h),p(ph),p(G),p(B)]),s.x0,1-s.xm,H,log='c',**k)
    def right(s,F,H,**k): s.Y0=1-s.line(s.y0)[0]; h,ph,G,B,a=s.cone(F,H); p=lambda c:sum(z*s.Y0**i for i,z in enumerate(c)); return s.march(np.array([p(h),p(ph),p(G),p(B)]),1-s.y0,1-s.xm,H,log='C',**k)
    def res(s,u):
        A,N,F,H=s.split(u); return ((s.left(A[:,None],N[:,None],H)-s.right(F[:,None],H))[...,0]/np.sqrt(s.nt)).ravel()
    def jac(s,u):
        A,N,F,H=s.split(u); K=s.K; e=1j*EPS; rep=lambda v,n:np.repeat(v[:,None]+0j,n,1)   # column 0: derivative with respect to H
        AA=rep(A,4*K); AA[:,1:2*K+1]+=e*s.Od; NN=rep(N,4*K); NN[:,2*K+1:]+=e*s.Ev; HH=np.full(4*K,H+0j); HH[0]+=e; L=s.left(AA,NN,HH)
        FF=rep(F,2*K+1); FF[:,1:]+=e*s.Od; H2=np.full(2*K+1,H+0j); H2[0]+=e; R=s.right(FF,H2)
        c=1/np.sqrt(s.nt); r=((L[...,0]-R[...,0]).real*c).ravel(); Li=L.imag.reshape(4*s.nt,-1)*c/EPS; Ri=R.imag.reshape(4*s.nt,-1)*c/EPS
        return r,np.c_[Li[:,1:],-Ri[:,1:],Li[:,0]-Ri[:,0]]
    def phase(s,u):                                      # tangent of a shift of the origin of t
        K=s.K; w=s.w; v=2*np.pi*np.arange(K); t=np.zeros(s.n); r=lambda c,q,w:np.r_[q*w,-c*w]; a=u[s.iA]; b=u[s.iB]; m=u[s.iN]; t[s.iA]=r(a[:K],a[K:],w); t[s.iB]=r(b[:K],b[K:],w); t[s.iN]=np.r_[0,m[K:]*v[1:],-m[1:K]*v[1:]]; return t/np.linalg.norm(t)
    def newton(s,u,it=25,tol=1e-11,verb=True,save=None,maxstep=.5):
        tr=[]; r=None
        for i in range(it):
            r,J=s.jac(u); nr=np.linalg.norm(r); ph=s.phase(u); d,_,_,sv=np.linalg.lstsq(np.vstack([J,ph]),-np.r_[r,0.],rcond=1e-14); nd=np.linalg.norm(d); lin=np.linalg.norm(r+J@d); lam=min(1.,maxstep/nd)
            while True:
                v=u+lam*d
                try:
                    with np.errstate(all='ignore'): q=np.linalg.norm(s.res(v))
                except (FloatingPointError,ValueError,np.linalg.LinAlgError): q=np.inf
                if q<nr*(1-.1*lam) or q<=1.02*lin and nd<1e-3 or nd<1e-4 and q<20*lin or lam<1e-3: break
                lam/=2
            tr.append((nr,nd,lam,2*u[-1],sv[-1],lin))
            if verb: print('   it %2d res %.3e lin %.1e step %.2e lam %.3g P %.8f smin %.1e steps %d'%(i,nr,lin,nd,lam,2*u[-1],sv[-1],s.steps),flush=True)
            if lam<1e-3: return u,tr,False
            u=v
            if save: np.savez(save,u=u,K=s.K)
            if nd<tol or nd<1e-6 and (q>.5*nr): return u,tr,True
        return u,tr,False
    def resample(s,u,K):
        o=s.K; m=min(o,K); w=np.zeros(6*K); q=type("q",(),dict(iA=slice(0,2*K),iB=slice(4*K-1,6*K-1))); 
        for S,T in ((s.iA,q.iA),(s.iB,q.iB)): w[T.start:T.start+m]=u[S.start:S.start+m]; w[T.start+K:T.start+K+m]=u[S.start+o:S.start+o+m]
        w[2*K:2*K+m]=u[2*o:2*o+m]; w[3*K:3*K+m-1]=u[3*o:3*o+m-1]; w[-1]=u[-1]; return w
    def guess(s,tau,h0,N,F,H):
        """values on a uniform grid tau=j/n of half a period"""
        n=len(h0); T=np.arange(n)/n; c=lambda f:np.r_[[2/n*f@np.cos(w*T) for w in s.w],[2/n*f@np.sin(w*T) for w in s.w]]*(np.r_[s.w,s.w]<np.pi*n*.99); v=2*np.pi*np.arange(s.K); e=np.r_[N.mean(),[2/n*N@np.cos(w*T)*(w<np.pi*n*.99) for w in v[1:]],[2/n*N@np.sin(w*T)*(w<np.pi*n*.99) for w in v[1:]]]; return np.r_[c(h0),e,c(F),H]
    def info(s,u):
        A,N,F,H=s.split(u); _,L=s.left(A[:,None],N[:,None],H,keep=True); _,R=s.right(F[:,None],H,keep=True); mu=max((1-Y[3]/Y[2]).max() for x,Y in L+R); a=s.cone(F[:,None],H)[4]; amp=lambda c:np.hypot(c[:s.K],c[s.K:]); z=amp(u[s.iA]),amp(u[s.iB]); return dict(P=2*H,a=a.mean(),amin=a.min(),amax=a.max(),mu=mu,swing=2*abs(s.Od@u[s.iA]).max(),tail0=z[0][-3:].max()/z[0].max(),tail1=z[1][-3:].max()/z[1].max())
