"""Second discretization, own operators: discontinuous Legendre elements in x (upwind flux), commutator-free 4th-order exponential steps in t.
Only the stored background h(t,x) is shared with amplitude_branch. usage dg.py NAME M NE K EPS NEPS"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np, resource; from numpy.polynomial import legendre as Lg; from scipy.linalg import expm; from scipy.interpolate import make_interp_spline as mis
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../no_mode']
class DG:
    def __init__(s,ne,k,eps):
        s.ne,s.k=ne,k; br=eps*np.sinh(np.linspace(0,np.arcsinh(1/eps),ne+1)); br[-1]=1; s.br=br; nq=k+6; q,w=Lg.leggauss(nq); n=ne*k; s.n=n; s.nq=nq; Q=ne*nq
        s.x=np.concatenate([br[e]+(br[e+1]-br[e])*(1+q)/2 for e in range(ne)]); s.w=np.concatenate([(br[e+1]-br[e])*w/2 for e in range(ne)])
        s.V=np.zeros((Q,n)); s.Vx=np.zeros((Q,n)); s.el=np.zeros((ne,n)); s.er=np.zeros((ne,n)); M=np.zeros(n); P=Lg.legvander(q,k-1); dP=np.array([Lg.legval(q,Lg.legder(np.eye(k)[j])) if j else 0*q for j in range(k)]).T
        # exact cumulative integral of the interpolant at the Gauss points
        C=np.linalg.inv(Lg.legvander(q,nq-1)); IP=np.array([Lg.legval(q,Lg.legint(np.eye(nq)[j],lbnd=-1)) for j in range(nq)]).T@C; s.I=np.zeros((Q,Q))
        for e in range(ne):
            a,b=slice(e*nq,(e+1)*nq),slice(e*k,(e+1)*k); h=br[e+1]-br[e]; s.V[a,b]=P; s.Vx[a,b]=dP*2/h; s.el[e,b]=(-1.)**np.arange(k); s.er[e,b]=1; M[b]=h/(2*np.arange(k)+1); s.I[a,a]=IP*h/2; s.I[a,:e*nq]=s.w[:e*nq]
        s.Mi=1/M; s.y=s.w@s.V; s.F=s.I@s.V; s.xi=1/s.x; s.T=s.V-s.F*s.xi[:,None]                                  # f, tau
    def ops(s,h):
        """h at the Gauss points -> matrices L0, Bk (coefficients), and fields"""
        th=h-(s.I@h)*s.xi; J=s.I@(th*th*s.xi); g=np.exp(J-J[-1]); gb=s.w@g; G=g/gb; B=(s.I@G)*s.xi; Bx=(G-B)*s.xi; hx=np.zeros_like(h); q,_=Lg.leggauss(s.nq); C=np.linalg.inv(Lg.legvander(q,s.nq-1))
        for e in range(s.ne): a=slice(e*s.nq,(e+1)*s.nq); hx[a]=Lg.legval(q,Lg.legder(C@h[a]))*2/(s.br[e+1]-s.br[e])
        W=(s.V*s.w[:,None]).T
        L0=W@((B-s.x)[:,None]*s.Vx+Bx[:,None]*s.T)
        Bf=np.interp(s.br[1:],np.r_[0,s.x,1],np.r_[G[0],B,1.])-s.br[1:]
        for e in range(s.ne-1):
            v=Bf[e]
            if v>=0: L0+=v*np.outer(s.er[e],s.el[e+1]-s.er[e])
            else: L0+=-v*np.outer(s.el[e+1],s.er[e]-s.el[e+1])
        Gam=s.I@((2*th*s.xi)[:,None]*s.T); c=(s.w*G)@Gam; dG=G[:,None]*(Gam-c); dB=(s.I@dG)*s.xi[:,None]
        Bk=W@(hx[:,None]*dB+(th*s.xi)[:,None]*(dG-dB)); s.fld=dict(th=th,G=G,B=B,Gam=Gam-c)
        return s.Mi[:,None]*L0,s.Mi[:,None]*Bk
if __name__=='__main__':
    a=sys.argv; nm=a[1]; m,ne,k=map(int,a[2:5]); s=DG(ne,k,float(a[5])); nE=int(a[6])
    if nm=='K13':
        # closed form (BRIDGE 1.4): x=sg sqrt(2-sg), theta=sqrt3 sg/(4-3sg); h=theta+int theta/x
        from scipy.optimize import brentq
        sg=np.array([brentq(lambda z:z*np.sqrt(2-z)-x,0,1) for x in s.x]); th=np.sqrt(3)*sg/(4-3*sg); hf=lambda t:th+s.I@(th*s.xi); H=1.7227; m=8; z0=1.
    else:
        import lib; d=lib.load(nm,400,(13,9) if nm=='s1el' else ()); qo=d['s']; ev=qo.ev if hasattr(qo,'ev') else qo.o.ev; hs=d['hs']@ev(s.x).T; H=d['H']; sp=mis(d['ts'],hs,k=7); hf=lambda t:sp(t); z0=float(d['sg'])
    dt=H/m; g3=np.sqrt(3)/6; A=[[s.ops(hf((i+c)*dt)) for c in (.5-g3,.5+g3)] for i in range(m)]; a1,a2=.25+g3,.25-g3
    def step(i,e): (P0,P1),(R0,R1)=A[i]; X=P0+e*P1; Y=R0+e*R1; return expm(dt*(a2*X+a1*Y))@expm(dt*(a1*X+a2*Y))
    def mono(e,keep=False):
        M=np.eye(s.n); E=[]
        for i in range(m): q=step(i,e); M=q@M; keep and E.append(q)
        return (M,E) if keep else M
    one=np.zeros(s.n); one[::k]=1
    print(a[1:],'n',s.n,'H %.5f'%H,'constants in kernel %.1e'%max(abs(A[0][0][0]@one).max(),abs(A[0][0][1]@one).max()),flush=True)
    lam=lambda z:np.log(abs(z))/H; prev=None; f=lambda w:' '.join('%+.4f(%s)'%(lam(z),('-' if z.real<0 else '+') if abs(z.imag)<1e-7*abs(z) else '%.2fpi'%(np.angle(z)/np.pi)) for z in w[:7])
    for e in np.linspace(0,1,nE+1):
        w,U,R=__import__('scipy.linalg',fromlist=['eig']).eig(mono(e),left=True); o=np.argsort(-abs(w)); w,U,R=w[o],U[:,o],R[:,o]; c0=np.argmin(abs(w-1)+(abs(U.conj().T@one)<1e-8)*0) if nm!='x' else -1
        j=int(np.argmin(abs(w-z0))) if prev is None and nm!='K13' else (int(np.argmax(abs(prev@R))) if prev is not None else None)
        if j is None:                                                    # K=1/3: phi and constants are both at +1: take the second vector h itself
            j=[i for i in np.argsort(abs(w-1))[:2]][-1]
        prev=U[:,j].conj()
        print('eps %.3f branch %+.5f (%s) | %s'%(e,lam(w[j]),'real' if abs(w[j].imag)<1e-7*abs(w[j]) else 'COMPLEX',f(w)),flush=True)
    if nm!='K13':
        # duality: left eigenvector rho of the leading mode; f*=rho/2 must satisfy 2 rho-L^dag rho = int_0^x L(rho')
        M,E=mono(1.,True); w,U=np.linalg.eig(M.T); j=int(np.argmax(abs(w))); l=U[:,j].real; rho=s.Mi*l; P0,P1=s.ops(hf(H)); L=P0+P1; r=s.V@rho; lhs=2*r-s.V@(s.Mi*(L.T@l))
        q,_=Lg.leggauss(s.nq); C=np.linalg.inv(Lg.legvander(q,s.nq-1)); rx=np.concatenate([Lg.legval(q,Lg.legder(C@r[i*s.nq:(i+1)*s.nq]))*2/(s.br[i+1]-s.br[i]) for i in range(ne)])
        c=s.Mi*((s.V*s.w[:,None]).T@rx); fL=s.F@(L@c); nn=lambda v:np.sqrt(s.w@v**2)
        print('duality: |rho(C)|/max %.1e, rho(0)/max %.1e, defect of 2rho-L^dag rho=int L rho\' relative %.1e (terms %.2f)'%(abs(rho[-k:].sum())/abs(r).max(),abs(s.el[0]@rho)/abs(r).max(),nn(lhs-fL)/nn(lhs),nn(lhs)/nn(r)))
        for i in (0,m//3): 
            P0,P1=s.ops(hf(i*dt)); F=s.F; W=s.w[:,None]; Om=F.T@(W*s.V); Om=Om-Om.T; b=P1.T@Om-np.outer(s.y@P1,s.y); C=s.fld['Gam']; cov=-(C.T@((s.w*s.fld['G'])[:,None]*C)); pol=np.array([s.Mi*((s.V*W).T@s.x**p) for p in range(7)]).T; n=lambda M:abs(pol.T@M@pol).max(); L=P0+P1
            print('phase %.2f: b+Cov defect %.1e size %.1e; omega law eps=1 defect %.1e'%(i/m,n(b-cov),n(cov),n(L.T@Om+Om@L-2*Om+np.outer(s.y,s.y@L)-np.outer(s.y@L,s.y))))
    print('rss MB %d'%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20))
