"""Newton iteration for solver.py with residual, matrices, and unknown in double-double arithmetic (dd.c) and with the linear algebra in the same arithmetic. In double precision the solves lose too many digits (see report).
usage: start(state in st/ or name in ladder/) out ne k eps N q [maxit]   ; saved after every step (h, hl = high and low parts); an existing converged 'out' is not recomputed"""
from solver import *; from scipy.linalg import lu_factor,lu_solve; import tempfile,shutil,ctypes as ct, mpmath as mp; from concurrent.futures import ThreadPoolExecutor as TP
lib_=ct.CDLL(D0+'/dd3.so'); mp.mp.prec=130; pt=lambda a:a.ctypes.data_as(ct.c_void_p)
def dd(a): a=np.asarray(a,dtype=object); o=np.zeros(a.shape+(2,)); f=o.reshape(-1,2); [f.__setitem__(i,(lambda h:(h,float(v-mp.mpf(h))))(float(v))) for i,v in enumerate(a.ravel())]; return o
def gauss01(k):
    x,_=np.polynomial.legendre.leggauss(k); X=[];W=[]
    for v in x:
        z=mp.mpf(float(v))
        for _ in range(5):
            p0,p1=mp.mpf(1),z
            for n in range(2,k+1): p0,p1=p1,((2*n-1)*z*p1-(n-1)*p0)/n
            dp=k*(z*p1-p0)/(z*z-1); z-=p1/dp
        X.append((1+z)/2); W.append(1/((1-z*z)*dp*dp))
    return np.array(X),np.array(W)
def mats(ne,k,eps,br=None):
    """D, DL, A, I1, AC, x, xi of ladder/full.py with X1=1, 130 bits"""
    m=mp.mpf; eps=m(repr(float(eps))); c=mp.asinh(1/eps); br=[c*e/ne for e in range(ne+1)] if br is None else [m(0)]+[m(float(v)) for v in br[1:-1]]+[c]; z=np.array([(1-mp.cos(mp.pi*j/(k-1)))/2 for j in range(k)]); bw=np.array([m(-1)**j*(m(1)/2 if j in (0,k-1) else 1) for j in range(k)]); nx=ne*(k-1)+1; O=lambda *s:np.array([[m(0)]*s[1] for _ in range(s[0])],dtype=object)
    D=O(k,k)
    for i in range(k):
        for j in range(k):
            if i!=j: D[i,j]=bw[j]/bw[i]/(z[i]-z[j])
        D[i,i]=-sum(D[i,j] for j in range(k) if j!=i)
    def ev(y):
        r=[]
        for v in y:
            q=[b/(v-w) if v!=w else None for b,w in zip(bw,z)]
            if None in q: r.append([m(int(a is None)) for a in q]); continue
            t=sum(q); r.append([a/t for a in q])
        return np.array(r,dtype=object)
    q,g=gauss01(k); V=[None]+[ev(z[i]*q) for i in range(1,k)]; Dg,DLg,I=O(nx,nx),O(nx,nx),O(nx,nx); acc=np.array([m(0)]*nx,dtype=object); x=[m(0)]*nx
    for e in range(ne):
        i0=e*(k-1); sl=slice(i0,i0+k); L=br[e+1]-br[e]; b0=br[e]; y=[b0+L*v for v in z]
        for j in range(k): x[i0+j]=eps*mp.sinh(y[j])
        De=D/(L*np.array([eps*mp.cosh(v) for v in y]))[:,None]; Dg[i0:i0+k,:]=m(0); Dg[sl,sl]=De; DLg[i0+1:i0+k,sl]=De[1:]
        for j in range(1,k): w=g*z[j]*L*np.array([eps*mp.cosh(b0+L*z[j]*v) for v in q]); r=acc.copy(); r[sl]=r[sl]+w@V[j]; I[i0+j]=r
        acc=I[i0+k-1].copy()
    DLg[0]=Dg[0]; x[-1]=m(1); x=np.array(x); xi=np.array([m(0)]+[1/v for v in x[1:]]); A=I*xi[:,None]; A[0,0]=m(1); return dict(D=dd(Dg),DL=dd(DLg),A=dd(A),I1=dd(I-I[-1]),AC=dd(I[-1]),x=dd(x),xi=dd(xi))
def radau_mp(q):
    P=lambda n,x:mp.legendre(n,x); c=[mp.findroot(lambda t:P(q-1,2*t-1)-P(q,2*t-1),mp.mpf(float(v))) for v in radau(q)[0][:-1]]+[mp.mpf(1)]; V=mp.matrix(q,q); W=mp.matrix(q,q)
    for i in range(q):
        for j in range(q): V[i,j]=c[i]**j; W[i,j]=c[i]**(j+1)/(j+1)
    a=W*V**-1; return np.array([[a[i,j] for j in range(q)] for i in range(q)],dtype=object)
class DDSol(Sol):
    """Newton step completely in double-double: element matrices, elimination, cyclic orthogonal reduction."""
    def __init__(s,*a,th=int(os.environ.get("TH","12")),**k): super().__init__(*a,**k); s.M=mats(s.ne,s.k,s.eps,s.br); s.add=dd(radau_mp(s.q)); s.th=th
    def step(s,h,H,sg,c0=None,extra=None):
        """extra (m,N,q,nx): m further right sides at the stages; their solutions are returned as a list. h (N,q+1,nx,2), H (high, low). returns dh, dH, |R|. Drift: h(t+H)=h(t)+c0, h(0,0) fixed"""
        N,nx,q=s.N,s.nx,s.q; M=s.M; n=q*nx; s.tmp=tempfile.mkdtemp(prefix='s6_'); Es=[None]*N; Z0=np.zeros((n,nx+2+(0 if extra is None else len(extra)))); Rs=np.zeros(N); Hm=mp.mpf(H[0])+mp.mpf(H[1]); ne_=0 if extra is None else len(extra)
        def one(i):
            m=nx+2+ne_; R=np.zeros((q,nx)); u=np.ascontiguousarray(h[i]); d=dd([Hm*mp.mpf(s.ds[i])])[0]; f=np.zeros((q,nx,2)); J=np.zeros((2,q,nx,nx))
            lib_.stagejac(q,nx,pt(u),*(pt(M[k]) for k in ('A','I1','AC','D','DL','x','xi')),pt(s.add),pt(d),pt(f),pt(J[0]),pt(J[1]),pt(R)); B=np.zeros((2,n,m)); B[0,:,:nx]=np.tile(np.eye(nx),(q,1)); B[0,:,nx]=-R.ravel()
            ff=np.zeros((q,nx,2)); lib_.stagerhs(q,nx,pt(f),pt(s.add),ct.c_double(d[0] if getattr(s,'mode',0) else s.ds[i]),pt(ff)); B[0,:,nx+1]=ff[...,0].ravel(); B[1,:,nx+1]=ff[...,1].ravel()
            for c in range(ne_): B[0,:,nx+2+c]=extra[c,i].ravel()
            A_=np.zeros((n,n),order='F')
            for r_ in range(q):
                for s_ in range(q): A_[r_*nx:(r_+1)*nx,s_*nx:(s_+1)*nx]=-d[0]*s.add[r_,s_,0]*J[0,s_]
            A_[np.arange(n),np.arange(n)]+=1; lu=lu_factor(A_,overwrite_a=True,check_finite=False); X=np.zeros((2,n,m)); r=B[0]; last=np.inf
            for it in range(8):                                                           # double LU, residual in double-double
                e=lu_solve(lu,r,check_finite=False); lib_.addm(ct.c_long(n*m),pt(X[0]),pt(X[1]),pt(np.ascontiguousarray(e))); c=abs(e).max()/abs(X[0]).max()
                if c<1e-22 or (it>2 and c>.1*last): break                                  # the next correction would be below 1e-30
                last=c; r=np.zeros((n,m)); lib_.elres(q,nx,m,pt(J[0]),pt(J[1]),pt(s.add),pt(d),pt(X[0]),pt(X[1]),pt(B[0]),pt(B[1]),pt(r))
            assert c<1e-22,c; Es[i]=X[:,-nx:].copy(); X[0].tofile(s.tmp+'/%d'%i); Rs[i]=abs(R).max()   # high part of the stages in a temporary folder (memory limit); single precision is not enough: its rough error near C disturbs the next step
        with TP(s.th) as p: list(p.map(one,range(N)))
        E=lambda i:Es[i]                                                                   # last stage
        ex=lambda i:E(i)[:,:,nx+2:]; A=np.stack([np.eye(nx),np.zeros((nx,nx))]); f=lambda i:np.concatenate([-E(i)[:,:,:nx],-E(i)[:,:,nx+1:nx+2],E(i)[:,:,nx:nx+1],ex(i)],2); C=f(0); st=[]
        P=2*nx+2+ne_; cuts=np.linspace(0,P,s.th+1).astype(int)
        with TP(s.th) as pool:
            for i in range(1,N-1):
                W=np.ascontiguousarray(np.concatenate([A,-E(i)[:,:,:nx]],1)); V=np.zeros_like(W); be=np.zeros((nx,2)); lib_.hqr(2*nx,nx,pt(W[0]),pt(W[1]),pt(V[0]),pt(V[1]),pt(be))
                T=np.zeros((2,2*nx,P)); T[:,:nx,nx:]=C; T[0,nx:,:nx]=np.eye(nx); T[:,nx:,2*nx]=-E(i)[:,:,nx+1]; T[:,nx:,2*nx+1]=E(i)[:,:,nx]; T[:,nx:,2*nx+2:]=ex(i)
                list(pool.map(lambda j:lib_.happ(2*nx,nx,pt(V[0]),pt(V[1]),pt(be),P,int(cuts[j]),int(cuts[j+1]),pt(T[0]),pt(T[1])),range(s.th)))
                st.append((W[:,:nx].copy(),T[:,:nx].copy())); A=T[:,nx:,:nx].copy(); C=T[:,nx:,nx:].copy(); Es[i]=None
        ft=s.o.rhs(h[0,:1,:,0])[0]; ft=ft/np.linalg.norm(ft); m=2*nx+1; L=np.zeros((2,m+1,m+1)); B=np.zeros((2,m+1,1+ne_)); L[:,:nx,:nx]=A; L[:,:nx,nx:m]=C[:,:,:nx+1]; B[:,:nx]=C[:,:,nx+1:]
        L[:,nx:2*nx,:nx]=-E(N-1)[:,:,:nx]; L[0,nx:2*nx,nx:2*nx]=sg*np.eye(nx); L[:,nx:2*nx,2*nx]=-E(N-1)[:,:,nx+1]; B[:,nx:2*nx,0]=E(N-1)[:,:,nx]; B[:,nx:2*nx,1:]=ex(N-1); L[0,2*nx,nx:2*nx]=ft; L[0,m,m]=1.
        if c0 is not None: L[0,nx:2*nx,m]=1.; L[0,m,m]=0.; L[0,m,nx]=1.
        assert lib_.lusolve(m+1,1+ne_,pt(L[0]),pt(L[1]),pt(B[0]),pt(B[1]))==0
        res=[]
        for r in range(1+ne_):
            z=np.ascontiguousarray(np.stack([B[0,:,r],B[1,:,r]],1)); d=[None]*N; d[N-1]=z[:nx].copy(); d[0]=z[nx:2*nx].copy(); dH=z[2*nx].copy()
            if r==0: s.dc=z[m,0]
            for i in range(N-2,0,-1): (W,T),d[i]=st[i-1],np.zeros((nx,2)); lib_.back(nx,P,2*nx+1+r,pt(W[0]),pt(W[1]),pt(T[0]),pt(T[1]),pt(d[i+1]),pt(d[0]),pt(dH),pt(d[i]))
            dh=np.zeros(h.shape[:3])
            for i in range(N): dh[i,0]=d[i][:,0]; o=np.zeros((q,nx)); lib_.stages(n,nx,nx+2+ne_,nx if r==0 else nx+1+r,pt(np.fromfile(s.tmp+'/%d'%i)),pt(Z0),pt(d[i]),pt(dH),pt(o)); dh[i,1:]=o
            res.append((dh,dH[0]))
        shutil.rmtree(s.tmp)
        if ne_: return res[0]+(Rs.max(),res[1:])
        dh,dH=res[0][0],[res[0][1]]
        return dh,dH[0],Rs.max()
    def newton(s,h,H,sg=-1.,c0=None,it=40,tol=1e-14,out=None,verb=True,amax=.2):
        """h (N,q+1,nx,2) double-double; step tolerance tol (rms). c0: drift per period (high, low part)"""
        t=time.time(); H=list(np.atleast_1d(H))+[0.]*(2-np.size(H)); s.tr=[]; s.c0=c0; plus=lambda X,y:(lambda v:[float(v),float(v-mp.mpf(float(v)))])(mp.mpf(X[0])+mp.mpf(X[1])+mp.mpf(y))
        for i in range(it):
            h=np.ascontiguousarray(h); dh,dH,r=s.step(h,H,sg,c0); nd=np.sqrt((dh**2).mean())+abs(dH); s.tr.append((r,nd))
            if verb: print('  it %d eq.res %.2e step rms %.2e max %.2e dH %.2e | P %.12f %.0fs rss %d'%(i,r,nd,abs(dh).max(),dH,2*H[0] if sg<0 else H[0],time.time()-t,rss()),flush=True)
            if not np.isfinite(nd): return h,H,False
            a=min(1.,amax/abs(dh).max(),.05*H[0]/max(abs(dH),1e-99)); b=np.ascontiguousarray((a*dh).ravel()); h=np.ascontiguousarray(h); lib_.addto(b.size,pt(h),pt(b)); H=plus(H,a*dH)
            if c0 is not None: s.c0=c0=plus(c0,a*s.dc)
            h[1:,0]=h[:-1,-1]; h[0,0]=sg*h[-1,-1] if c0 is None else dd([mp.mpf(v[0])+mp.mpf(v[1])-mp.mpf(c0[0])-mp.mpf(c0[1]) for v in h[-1,-1]])
            ok=nd<tol
            if out: s.save(out,h,H,sg,ok)
            if ok: return h,H,True
        return h,H,False
    def save(s,f,h,H,sg=-1.,ok=False): np.savez(f+'.tmp.npz',h=h[...,0],hl=h[...,1],H=H[0],Hl=H[1],ne=s.ne,k=s.k,eps=s.eps,q=s.q,sb=s.sb,sg=sg,c0=np.nan if s.c0 is None else s.c0[0],c0l=0. if s.c0 is None else s.c0[1],ok=ok,tr=np.array(s.tr),**({} if s.br is None else dict(br=s.o.br))); os.replace(f+'.tmp.npz',f+'.npz')
def start(nm,n):
    f=D0+'/st/'+nm
    if os.path.exists(f+'.npz'):
        s0,h0,H=load(f); z=np.load(f+'.npz')
        if (s0.ne,s0.k,s0.eps,s0.N,s0.q)==(n.ne,n.k,n.eps,n.N,n.q) and (s0.sb==n.sb).all() and (s0.br is None)==(n.br is None) and (n.br is None or abs(s0.br-n.br).max()<1e-14): return np.stack([h0,z['hl'] if 'hl' in z.files else 0*h0],-1),[H,float(z['Hl']) if 'Hl' in z.files else 0.]
        h=s0.interp_to(h0,n)
    else: h,H=from_ladder(nm,n)
    return np.stack([h,0*h],-1),[H,0.]
if __name__=='__main__':
    # the element boundaries in x and t are adapted to the start state when it is a state of st/
    a=sys.argv; ne,k,eps,N,q=int(a[3]),int(a[4]),float(a[5]),int(a[6]),int(a[7]); f=D0+'/st/'+a[2]; sb=br=None; done=os.path.exists(f+'.npz')
    if done and a[1]!=a[2]: a[1]=a[2]                                                             # resume from the saved state
    if a[1]==a[2]: z=np.load(f+'.npz'); sb=z['sb']; br=z['br'] if 'br' in z.files else None
    elif os.path.exists(D0+'/st/'+a[1]+'.npz'): s0,h0,_=load(D0+'/st/'+a[1]); same=(s0.ne,s0.k,s0.eps,s0.N,s0.q)==(ne,k,eps,N,q) and s0.br is not None; sb=s0.sb if same else mesh(s0,h0,N); br=s0.br if same else xmesh(s0,h0,ne,k,eps)
    if done and bool(np.load(f+'.npz')['ok']): n=Sol(ne,k,eps,N,q,sb,br); print('converged before'); _,h,H=load(f)
    else: n=DDSol(ne,k,eps,N,q,sb,br); h,H=start(a[1],n); h,H,ok=n.newton(h,H,out=f,it=int(a[8]) if len(a)>8 else 40); print('converged',ok); h,H=h[...,0],H[0]
    report(a[2],n,h,H)
