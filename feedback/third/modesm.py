"""Growing modes with analyticity at C imposed by the series, not by a grid. Perturbation e^{(lam+i om)t} d(t,x), d antiperiodic (multiplier of the map h->-h after H is e^{(lam+i om)H}; |om|<=pi/H covers all).
Linearized fields come from the first order (imaginary) parts of the nonlinear code: columns are doubled, d=a+ib, and d/dt gains lam*a-om*b, lam*b+om*a.
Square matrix M(z): mismatch of h, ph, G projected on K harmonics, for the unknowns phc, Nc, ph1. Modes = zeros of det M. The unused fourth equation (B) is a check: the smallest singular value of the full matrix."""
from twom import *; from two import EPS
class Lin(TwoM):
    z=0j
    def add(s,X):
        n=X.shape[1]//2; a,b=X.imag[:,:n],X.imag[:,n:]; l,o=s.z.real,s.z.imag; return 1j*np.c_[l*a-o*b,l*b+o*a]
    def cplx(s,X): n=X.shape[1]//2; return X.imag[:,:n]+1j*X.imag[:,n:]
    def pack(s,re,c): return np.c_[re+0*c.real,re+0*c.real]+1j*np.c_[c.real,c.imag]
def patch(name,old,new):
    import two,inspect,textwrap
    src=textwrap.dedent(inspect.getsource(getattr(two.Two,name)))
    for o,n in zip(old,new): assert src.count(o)==1,(name,o,src.count(o)); src=src.replace(o,n)
    d={}; exec(src,vars(two),d); setattr(Lin,name,d[name])
patch('f',['rm(s.D,h)/H'],['(rm(s.D,h)/H+s.add(h))'])
patch('center',['rm(s.D,h[k])/H'],['rm(s.D,h[k])/H+s.add(h[k])'])
patch('cone',['dp=rm(s.D,F)/H;','r1=R.imag+c.imag*u-(1/H).imag*(D@u); return u+1j*sv(r1)'],['dp=rm(s.D,F)/H+s.add(F);','r1=s.cplx(R)+s.cplx(c)*u[:,:1]; w=S@np.linalg.solve(T@(D/H0-np.diag(re(c)[:,0]))@S+s.z*np.eye(S.shape[1]),T@r1); return s.pack(u[:,:1],w)'])
def mat(s,u,z):
    s.z=complex(z); A,N,F,H=s.split(u); K=s.K; e=1j*EPS; m=4*K-1; rep=lambda v,n:np.repeat(v[:,None]+0j,n,1)
    AA=rep(A,2*m); AA[:,:2*K]+=e*s.Od; NN=rep(N,2*m); NN[:,2*K:m]+=e*s.Ev; HH=np.float64(H); L=s.left(AA,NN,HH); FF=rep(F,4*K); FF[:,:2*K]+=e*s.Od; R=s.right(FF,HH)
    c=lambda X,n:(X.imag[...,:n]+1j*X.imag[...,n:])/EPS; return np.concatenate([c(L,m),-c(R,2*K)],2)      # (4,nt,6K-1)
def square(s,M): return np.vstack([s.PO@M[0],s.PO@M[1],s.PE@M[2]])
def smin(s,M): return np.linalg.svd(M.reshape(-1,M.shape[2])/np.sqrt(s.nt),compute_uv=False)[-1]
def root(s,u,z,it=12):
    """Newton for det M=0 : z -> z - 1/tr(M^-1 M')"""
    for i in range(it):
        d=1e-4; M=square(s,mat(s,u,z)); D=(square(s,mat(s,u,z+d))-square(s,mat(s,u,z-d)))/2/d; st=1/np.trace(np.linalg.solve(M,D)); z=z-st
        if abs(st)<1e-9: break
    return z,abs(st),smin(s,mat(s,u,z))
def mk_(f,K,**k):
    z=np.load(f); s=TwoM(K,mp=z['mp'],ln=z['ln'],xm=float(z['xm']),**k); v=z['u'] if int(z['K'])==K else s.newton(Two(int(z['K'])).resample(z['u'],K),verb=False,maxstep=1.,it=12)[0]; return Lin(K,mp=z['mp'],ln=z['ln'],xm=float(z['xm']),**k),v,s
if __name__=='__main__':
    f=sys.argv[1]
    for K in map(int,sys.argv[2].split(',')):
        s,v,t=mk_(f,K); a=t.info(v)['a']; print(f,'K',K,'P',2*v[-1],'res',np.linalg.norm(t.res(v)),'a',a,'smin at z=0.2',smin(s,mat(s,v,.2)),flush=True)
        for z in [1-a+.01]+[complex(q) for q in sys.argv[3:]]: z,st,sm=root(s,v,z); print('  mode',np.round(z,7),'last step %.0e smin %.1e'%(st,sm),'multiplier',np.round(np.exp(z*v[-1]),3),'1-<a> = %.7f'%(1-a),flush=True)
