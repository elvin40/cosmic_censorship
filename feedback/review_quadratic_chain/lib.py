"""Second referee. Flow: ../review_quadratic_cones/flow.py (finite differences on a moving grid, RK4; written by the first referee, independent of the reviewed code; its generator is verified here in gencheck.py against a complex-step derivative of my own right side).
Own here: arrival time, weights, cones, S-lemma tests by direct eigenvalues on ALL grid functions (no splines), rays.
Times: tau = time after the outermost zero of theta reaches rho_c. Cone: <u,p>^2 >= g <p,p>, weight w, modulo V_x."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
import numpy as np; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../review_quadratic_cones']
import flow; from flow import Flow; from scipy.special import jv; from scipy.optimize import brentq
S6=D+'/../solution_6/st/'; CL=D+'/../cone_long_period/st/'; flow.FILES.update({'5A':CL+'s5A','5C':S6+'s5C','6A':S6+'s6A','6B':S6+'s6B','7b':S6+'b7','31':CL+'d31B','41':CL+'d41B','61':CL+'d61B'})
CA=os.environ.get('CACHE','/tmp/rqc_cache'); os.makedirs(CA,exist_ok=True); un=lambda v:v/np.linalg.norm(v)
def arrival(b):
    n=1600; q=[]
    for i in range(n+1):
        f=b.bg(i/n); x,t=f['x'],f['th']; k=np.where(t[1:-1]*t[2:]<0)[0]+1; q.append((x[k[-1]]-t[k[-1]]*(x[k[-1]+1]-x[k[-1]])/(t[k[-1]+1]-t[k[-1]]))/f['rc']-1 if len(k) else -1)
    i=next(i for i in range(1,n+1) if q[i-1]>0>=q[i]); return (i-1+q[i-1]/(q[i-1]-q[i]))/n*b.H
def get(nm,N):
    b=Flow(nm,N); fn=CA+'/arr_%s.npy'%nm
    if not os.path.exists(fn): np.save(fn,arrival(Flow(nm,300)))
    b.tf=float(np.load(fn)); return b
def prop(b,t0,t1,nm,N):
    fn=CA+'/P_%s_%d_%g_%g.npy'%(nm,N,t0,t1)
    if not os.path.exists(fn): np.save(fn,b.seg((b.tf+t0)/b.H,(b.tf+t1)/b.H)[0])
    return np.load(fn)
def W(f,a,far=None,c=None):
    """X^2 (1+X^2)^(-(a+2)/2) (1-x), a=2: exit weight; c: factor 1/(1+X^2)+1/100"""
    X=f['x']/f['rc']; w=X**2*(1+X*X)**(-(a+2)/2)*(1-f['x']); return w*(1/(1+X*X)+.01) if c else w
class Fr:
    def __init__(s,b,f,w,quot=True): s.r=np.sqrt(np.maximum((b.C[-1]*f['xs'])*w,0)); s.i=s.r>1e-14*s.r.max(); s.e=un(s.r*f['Vx']) if quot else 0*s.r; s.b,s.f=b,f
    def pr(s,Y): return Y-np.outer(s.e,s.e@Y) if Y.ndim>1 else Y-s.e*(s.e@Y)
    def ax(s,q): return un(s.pr(s.r*q))
def red(P,F,G):
    """matrix of P between the orthonormal coordinates r p of the two frames (all grid functions), quotient removed on both sides"""
    ri=np.where(F.i,1/np.where(F.i,F.r,1),0); M=G.pr(G.r[:,None]*P*ri[None]); return M-np.outer(M@F.e,F.e)
def low(M,ue,ux,ge,gx,e,i,mus=None):
    """max over mu of the smallest eigenvalue of (M^T Q_x M - mu Q_e)/(mu ge) on the complement of e (coordinates i)"""
    a=M.T@ux; G=M.T@M; n=i.sum(); best=-9; out=[]
    A=(np.outer(a,a)-gx*G)[np.ix_(i,i)]; B=(np.outer(ue,ue))[np.ix_(i,i)]; E=1e6*np.outer(e,e)[np.ix_(i,i)]; lt=np.log(a@a)
    f=lambda l:np.linalg.eigvalsh((A/np.exp(l)-B)/ge+np.eye(n)+E)[0]
    L=np.linspace(lt-7,lt+3,15)
    for _ in range(3): v=np.array([f(l) for l in L]); k=int(v.argmax()); best=max(best,v[k]); L=np.linspace(L[max(k-1,0)],L[min(k+1,len(L)-1)],7)
    return best,L[3]
def minA(G,b,A):
    """max of |Mp|^2 over b.p=1, |p|^2<=A (G=M^T M): min over mu of mu A - 1/(b.(mu-G)^{-1}b), mu > top of G on ker b. Exact trust-region value."""
    nb=np.linalg.norm(b); u=b/nb; Pk=G-np.outer(u,u@G); Pk=Pk-np.outer(Pk@u,u); m0=max(np.linalg.eigvalsh((Pk+Pk.T)/2)[-1],1e-300); s,U=np.linalg.eigh(G); c=(U.T@b)**2
    def f(l): mu=m0*(1+np.exp(l)); d=mu-s; d=np.where(abs(d)<1e-15*abs(mu),1e-15*mu,d); return mu*A-1/(c/d).sum()
    from scipy.optimize import minimize_scalar
    return min(minimize_scalar(f,bounds=q,method='bounded',options=dict(xatol=1e-6)).fun for q in ((-25,-8),(-10,2),(0,25)))
def maxexit(M,ue,ux,ge,F,tol=1e-4):
    """largest gx with M{Q_e>=0} in {Q_x>=0}; 0 if none. Feasibility by the eigenvalue test"""
    a=M.T@ux; G=M.T@M; i=F.i; n=i.sum(); E=1e6*np.outer(F.e,F.e)[np.ix_(i,i)]; aa=np.outer(a,a)[np.ix_(i,i)]; G=G[np.ix_(i,i)]; B=ge*np.eye(n)-np.outer(ue,ue)[np.ix_(i,i)]+E; lt=np.log(a@a)
    def ok(g):
        h=lambda l:np.linalg.eigvalsh((aa-g*G)/np.exp(l)+B)[0]; L=np.linspace(lt-8,lt+3,12)
        for _ in range(3):
            v=np.array([h(l) for l in L]); k=int(v.argmax())
            if v[k]>0: return True
            L=np.linspace(L[max(k-1,0)],L[min(k+1,len(L)-1)],6)
        return False
    if not ok(1e-4): return 0.
    lo,hi=1e-4,1.
    while hi-lo>tol*10: m=(lo+hi)/2; lo,hi=(m,hi) if ok(m) else (lo,m)
    return lo
def thresh(M,ue,ux,gx,F):
    """smallest ge with M{Q_e>=0} in {Q_x>=0}"""
    a=M.T@ux; G=M.T@M; i=F.i; n=i.sum(); E=1e6*np.outer(F.e,F.e)[np.ix_(i,i)]; A=(np.outer(a,a)-gx*G)[np.ix_(i,i)]; B=np.outer(ue,ue)[np.ix_(i,i)]; lt=np.log(a@a)
    f=lambda l:-np.linalg.eigvalsh(A/np.exp(l)-B+E)[0]; L=np.linspace(lt-9,lt+3,18); best=9
    for _ in range(4): v=np.array([f(l) for l in L]); k=int(v.argmin()); best=min(best,v[k]); L=np.linspace(L[max(k-1,0)],L[min(k+1,len(L)-1)],7)
    return best
def first_mu(Z): return brentq(lambda m:jv(m,Z),*br(Z))
def br(Z):
    m=np.linspace(Z,0,4000); v=jv(m,Z); k=np.where(v[1:]*v[:-1]<0)[0][0]; return m[k+1],m[k]
def plateau(x,rc,Z):
    """plateau Bessel solution as p: x^-2 q^-nu J_nu(q), log x -> log x-1, factor X^2/(1+X^2); nu-1 = largest zero of mu -> J_mu(Z)"""
    nu=first_mu(Z)+1; Lc=-np.log(rc); xx=np.maximum(x,1e-12); q=Z*np.sqrt(np.clip((1-np.log(xx))/(Lc+1),1e-12,1)); X=x/rc; y=q**-nu*jv(nu,q); return y/abs(y).max()/xx**2*rc**2*X**2/(1+X**2)

class Id:
    def __init__(s,n,e=None): s.i=np.ones(n,bool); s.e=np.zeros(n) if e is None else e
# Logs named *_6_* and *_7A_* were made with solution_6/st/s6C and s7A, which were removed from that folder during this review. Current names: 5C, 6A, 6B (converged), 7 and 7b (approximate).
