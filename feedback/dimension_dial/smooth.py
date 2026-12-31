"""Branch S: solutions analytic at the cone, 4+q dimensions, symmetry SO(3) x (Einstein internal space of real dimension q, Ric>0).
u-gauge, chi = phi/kappa (shifted), k2=q/(q+2). F=0 background; 2(1+x d_x) chi_tau = F(chi). Rate 1 = shift of u.
Rates: lam (per -log(-u)); D-dimensional proper time rate = lam*(q+2)/2; Theorem 3 value lam=2(1+q)/(q+2)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','higher_dim'))
import numpy as np, scipy.linalg as la
from modes import grid
from numpy.polynomial import chebyshev as C
class G: pass
def mk(N,X,Lx=1.):
    o=G(); o.x,o.D,o.I=grid(N,X,Lx); o.X=X; o.L=Lx; o.K=np.log(1+X/Lx); return o
def interp(o,p,x):
    c=2*np.log1p(o.x/o.L)/o.K-1; co=np.linalg.solve(C.chebvander(c,len(c)-1),p); return C.chebval(2*np.log1p(x/o.L)/o.K-1,co)
def met(p,k2,o):
    x,q=o.x,o.D@p; g=np.exp(k2*(o.I@(x*q*q))); return g,(o.I@((1+2*k2*x*x*np.exp(2*p))*g))/x,q
def F(p,k2,o):
    x,D=o.x,o.D; g,gt,q=met(p,k2,o); return -2*x*(D@(p+x*q))-2+2*gt*q+x*(D@(gt*q))+2*x*g*np.exp(2*p)
def jac(p,k2,o):
    n=len(p); J=np.zeros((n,n))
    for j in range(n): z=p.astype(complex); z[j]+=1e-30j; J[:,j]=F(z,k2,o).imag/1e-30
    return J
def newton(p,k2,o,it=30):
    for i in range(it):
        d=np.linalg.solve(jac(p,k2,o),-F(p,k2,o)); m=abs(d).max(); p=p+d*min(1,.5/m)
        if m<1e-9: return p
    raise RuntimeError('newton')
def cone(p,k2,o):
    from scipy.optimize import brentq
    h=met(p,k2,o)[1]-2*o.x; return brentq(lambda t:interp(o,h,t),.05*o.X,o.X)
def rates(p,k2,o):
    x=o.x; w,v=la.eig(np.linalg.solve(2*(np.eye(len(x))+x[:,None]*o.D),jac(p,k2,o))); j=np.argsort(-w.real); return w[j],v[:,j]
def yS(p,k2,o,xc):   # y* and S^2/R^2 (Einstein unit lam=1): e^{-2chi}/(x^2) up to norm so that S=R <=> eq radii
    g,gt,q=met(p,k2,o); return interp(o,gt/g,xc)
def track(q0,q1,dq,N,p=None,o=None,Xf=1.05,log=True,out=None):
    q=q0; 
    if p is None: o=mk(N,.5*Xf); p=-np.log(1-o.x)+0*o.x; p=p+.5*np.log(1.)
    res=[]
    while True:
        k2=q/(q+2); p=newton(p,k2,o); xc=cone(p,k2,o)
        X=Xf*xc
        if abs(X/o.X-1)>1e-3:
            o2=mk(N,X,o.L); p=interp(o,p,np.minimum(o2.x,o.X*1.02)); o=o2; p=newton(p,k2,o); xc=cone(p,k2,o)
        w,_=rates(p,k2,o); r=[complex(z) for z in w if z.real>-1.2]
        res.append((q,r)); 
        if log: print('q %.4f D %.4f xc %.5f chi0 %.5f y* %.5f  lam:'%(q,4+q,xc,p[0],yS(p,k2,o,xc)),np.round(w[:5],5),' Thm3 lam %.5f'%(2*(1+q)/(q+2)),file=out,flush=True)
        if abs(q-q1)<1e-9: return p,o,res
        q+=np.sign(q1-q)*min(dq,abs(q1-q))
if __name__=='__main__':
    N=int(sys.argv[1]); 
    o=mk(N,.525); p=-np.log(1-o.x); print('residual of -log(1-x) at q=0:',abs(F(p,0.,o)).max())
    track(0.,float(sys.argv[2]),float(sys.argv[3]),N)
