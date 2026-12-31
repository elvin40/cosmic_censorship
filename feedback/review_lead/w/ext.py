"""Echoing interior solved on 0<=x<=XL with XL>1, across the past cone C (x=1). h_t=(gb/gb1-x)h_x+(g-gb)b/gb1. The coefficient of h_x is positive at x=0, zero at x=1 and negative at x=XL, so no boundary condition is needed.
A rough part |1-x|^e now lies inside the interval and polynomials do not represent it. Class: h(t+P/2)=-h(t). Unknown: h on (nt,nx), om=1/P."""
import sys,os; E=os.path.abspath('../../examples'); sys.path.insert(0,E); sys.dont_write_bytecode=True
import warnings; warnings.filterwarnings('ignore')
import numpy as np, scipy.linalg as sl
from scipy.special import roots_jacobi
from dss import dtau
class XE:
    def __init__(s,nx,XL):
        s.nx,s.XL=nx,XL; k=np.arange(nx); s.c=np.cos(np.pi*k[::-1]/(nx-1)); y=(1+s.c)/2; s.x=XL*y; V=np.cos(np.outer(np.arccos(s.c),k)); s.Vi=np.linalg.inv(V)
        w=np.ones(nx); w[0]=w[-1]=.5; w=w*(-1.)**k; d=s.x[:,None]-s.x+np.eye(nx); s.D=w/w[:,None]/d; np.fill_diagonal(s.D,0); np.fill_diagonal(s.D,-s.D.sum(1))
        q,wq=roots_jacobi(nx,0,0); q=(1+q)/2; wq=wq/wq.sum(); s.Av=np.einsum('q,iqj->ij',wq,np.array([s.ev(xx*q) for xx in s.x])); s.B=s.D@s.Av; s.J=s.x[:,None]*s.Av; s.e1=s.ev(np.array([1.]))[0]
    def ev(s,x): return np.cos(np.outer(np.arccos(np.clip(2*np.asarray(x)/s.XL-1,-1,1)),np.arange(s.nx)))@s.Vi
def rhs(o,h,jac=False):
    x=o.x; b=h@o.B.T; g=np.exp((x*b*b)@o.J.T); gb=g@o.Av.T; hx=h@o.D.T; g1=(gb@o.e1)[:,None]; S=x*(g@o.B.T); F=(gb/g1-x)*hx+S*b/g1      # B f=(f-Av f)/x
    if not jac: return F
    dg=g[:,:,None]*(o.J@((2*x*b)[:,:,None]*o.B)); dgb=o.Av@dg; d1=(np.einsum('y,iyj->ij',o.e1,dgb)/g1)[:,None,:]; dS=x[:,None]*(o.B@dg)
    return F,(gb/g1-x)[:,:,None]*o.D+(hx/g1)[:,:,None]*dgb-(gb/g1*hx+S*b/g1)[:,:,None]*d1+(b/g1)[:,:,None]*dS+(S/g1)[:,:,None]*o.B
class PE:
    def __init__(s,nt,nx,XL): s.nt,s.nx,s.o=nt,nx,XE(nx,XL); s.Dt=dtau(nt,True); s.n=nt*nx
    def F(s,u,jac=False):
        h=u[:s.n].reshape(s.nt,s.nx); om=u[s.n]; r=rhs(s.o,h,jac); f=r[0] if jac else r; ht=s.Dt@h; R=(om*ht-f).ravel()
        if not jac: return R
        J=np.zeros((s.n+1,s.n+1)); J[:s.n,:s.n]=om*np.kron(s.Dt,np.eye(s.nx))
        for i in range(s.nt): q=slice(i*s.nx,(i+1)*s.nx); J[q,q]-=r[1][i]
        J[:s.n,s.n]=ht.ravel(); J[s.n,:s.n]=ht.ravel()/np.linalg.norm(ht); return R,J
    def newton(s,u,it=30,tol=1e-10,verb=False):
        sc=np.r_[np.full(s.n,1/np.sqrt(s.n)),10.]; lam=1.; tr=[]
        with np.errstate(all='ignore'):
            for i in range(it):
                R,J=s.F(u,True)
                if not np.isfinite(R).all(): return u,tr,False
                lu=sl.lu_factor(J); d=-sl.lu_solve(lu,np.r_[R,0.]); nd=np.linalg.norm(d*sc); tr.append((nd,np.sqrt(np.mean(R**2)),1/u[s.n]))
                if verb: print('    step %.2e rms residual %.2e P %.6f'%tr[-1],flush=True)
                if nd<tol: return u+d,tr,True
                lam=min(1.,2*lam)
                for _ in range(10):
                    v=u+lam*d; Rv=s.F(v)
                    if np.isfinite(Rv).all() and np.linalg.norm(sl.lu_solve(lu,np.r_[Rv,0.])*sc)<(1-lam/4)*nd: break
                    lam/=2
                else: return u,tr,False
                u=v
        return u,tr,False
def resample(p,u,q):
    h=u[:p.n].reshape(p.nt,p.nx)@p.o.ev(np.minimum(q.o.x,p.o.XL)).T; f=np.r_[h,-h]; n=2*p.nt; m=2*q.nt; c=np.fft.fft(f,axis=0)/n; C=np.zeros((m,q.nx),complex); K=(min(n,m)-1)//2; C[:K+1]=c[:K+1]; C[-K:]=c[-K:]; return np.r_[np.real(np.fft.ifft(C,axis=0)*m)[:q.nt].ravel(),u[p.n]]
def info(p,u):
    h=u[:p.n].reshape(p.nt,p.nx); o=p.o; b=h@o.B.T; g=np.exp((o.x*b*b)@o.J.T); gb=g@o.Av.T; f=np.r_[h,-h]; c=abs(np.fft.fft(f,axis=0)).max(1); K=p.nt; cx=abs(h@o.Vi.T).max(0); xi=np.linspace(0,1,201); mu=(1-gb/g)@o.ev(xi).T
    return dict(P=1/u[p.n],a=np.mean((g@o.e1)/(gb@o.e1)-1),mu=mu.max(),mu_all=(1-gb/g).max(),amp=2*abs(h[:,0]).max(),tail_t=c[max(1,K-4):K].max()/c.max(),tail_x=cx[-3:].max()/cx.max())
fm=lambda i:{k:float('%.7g'%x) for k,x in i.items()}
if __name__=='__main__':                              # check on the known threshold solution
    from dss import Prob; import dss
    z=np.load(E+'/sol/threshold.npz'); p=Prob(64,96); h=z['u'][:p.n].reshape(64,96)
    q=PE(24,30,1.1); w=np.r_[(dss.resample(p,z['u'],Prob(24,96))[:-1].reshape(24,96)@np.cos(np.outer(np.arccos(np.clip(2*np.minimum(q.o.x,1)-1,-1,1)),np.arange(96))@p.o.Vi).T if False else np.zeros((24,30))).ravel(),z['u'][-1]] if False else None
    xx=q.o.x; m=xx<=1; H=dss.resample(p,z['u'],Prob(24,96))[:-1].reshape(24,96); Y=np.zeros((24,30)); Y[:,m]=H@p.o.ev(xx[m]).T; s1=H@(p.o.D[-1]); Y[:,~m]=H[:,-1:]+s1[:,None]*(xx[~m]-1); u=np.r_[Y.ravel(),z['u'][-1]]
    for fac in (1.,1.05,1.15):
        v,tr,ok=q.newton(u*np.r_[np.full(q.n,fac),1/fac]); print('start factor',fac,ok,fm(info(q,v)))
    pp,uu=q,v
    for n in ((32,40),(48,48)): q=PE(*n,1.1); v,tr,ok=q.newton(resample(pp,uu,q)); print(n,ok,fm(info(q,v)),flush=True); pp,uu=q,v
