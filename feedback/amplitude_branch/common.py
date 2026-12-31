"""Backgrounds on a chosen element grid (NE K EPS), frozen generator L0, back-reaction Bk, symplectic form, closed-form back-reaction b=-Cov_G. Reuses no_mode/lib.py, ladder/full.py, return_map/family.py."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np, resource; from scipy.linalg import expm
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../return_map',D+'/../ladder',D+'/../no_mode']; import lib,full
g3=np.sqrt(3)/6; rss=lambda:'rss MB %d'%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
class BG:
    def __init__(s,nm,m,ne,k,eps):
        o=s.o=full.S(9,ne,k,eps,X1=1.); s.nm,s.m,s.x,s.nx=nm,m,o.x,o.nx
        if nm[0]=='K':
            import family as fm; K=1/3 if nm=='K13' else float(nm[1:]); o.del_=1-o.x; o.del_[-1]=0; o.del_[0]=1; h,_=fm.state(K,o); s.H=1.7227; s.ts=np.linspace(0,s.H,m+1); s.hs=h[None]+np.sqrt(K)*s.ts[:,None]; s.sg=1.
        else:
            d=lib.load(nm,m,(13,9) if nm=='s1el' else ()); s.H,s.ts,s.sg=d['H'],d['ts'],d['sg']; q=d['s']; s.hs=d['hs']@(q.ev(o.x) if hasattr(q,'ev') else q.o.ev(o.x)).T
        s.f,s.L=o.rhs(s.hs,True); s.th,s.G,s.B=o.fields(s.hs); I=np.eye(s.nx); s.Th=I-o.A; v=s.B-o.x
        s.L0=np.where((v>=0)[:,:,None],v[:,:,None]*o.D,v[:,:,None]*o.DL)+((s.G-s.B)*o.xi)[:,:,None]*s.Th; s.Bk=s.L-s.L0; s.mean=o.A[-1]; s.a=s.G[:,-1]-1; s.kap=np.trapezoid(s.a,s.ts)/s.H; s.z=-s.f@s.mean
        q_,w=np.polynomial.legendre.leggauss(14); br=o.eps*np.sinh(o.br); s.xq=np.concatenate([br[e]+(br[e+1]-br[e])*(1+q_)/2 for e in range(ne)]); s.w=np.concatenate([(br[e+1]-br[e])*w/2 for e in range(ne)])
        V=s.V=o.ev(s.xq); s.VA=V@o.A; s.VT=V@s.Th; X=s.VA.T@((s.w*s.xq)[:,None]*s.VT); s.Om=X-X.T                       # omega(p,q)=p.Om.q
    def Gam(s,i): return s.o.I@((2*s.th[i]*s.o.xi)[:,None]*s.Th)          # delta log g
    def b(s,i):                                                            # -Cov_G(Gamma,Gamma)
        W=s.w*(s.V@s.G[i]); W=W/W.sum(); C=s.V@s.Gam(i); C=C-W@C; return -C.T@(W[:,None]*C)
    def Q(s,i): return s.o.eC@(s.Gam(i))-(lambda W:W@(s.V@s.Gam(i)))((lambda W:W/W.sum())(s.w*(s.V@s.G[i])))      # response of log(1+a_C)
    def F(s,i,e=1.):                                                       # 2 int (B-x) tau^2 + 2 int x psibar^2 - e Var_G(Gamma)
        return 2*s.VT.T@((s.w*(s.V@(s.B[i]-s.x)))[:,None]*s.VT)+2*s.VA.T@((s.w*s.xq)[:,None]*s.VA)+e*s.b(i)
    def gauss(s,A):
        m=s.m; P=np.concatenate([A[-3:-1],A,A[1:3]]); return [sum(np.prod([(c-b)/(a-b) for b in range(-2,4) if b!=a])*P[a+2:a+2+m] for a in range(-2,4)) for c in (.5-g3,.5+g3)]
    def maps(s,e):
        if not hasattr(s,'g0'): s.g0,s.g1=s.gauss(s.L0),s.gauss(s.Bk)
        dt=s.H/s.m; E=[]
        for i in range(s.m): a,b=s.g0[0][i]+e*s.g1[0][i],s.g0[1][i]+e*s.g1[1][i]; E.append(expm(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b)))
        M=np.eye(s.nx)
        for q in E: M=q@M
        return E,M
fmt=lambda w,H:' '.join('%+.4f(%s)'%(np.log(abs(z))/H,('-' if z.real<0 else '+') if abs(z.imag)<1e-7*abs(z) else '%.2fpi'%(np.angle(z)/np.pi)) for z in w)
