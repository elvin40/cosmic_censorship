"""Background of solution 1 on the outgoing cones u=const, scaled to |u|=1: v=-(1-s), X=s/2, T=-(2-s)/2, s in [0,1]; s=0 center, s=1 past cone.
u=-e^{-mu sg}. R=mu X/(mu+xi^2 Q). Floating point."""
import os,sys
os.environ['OMP_NUM_THREADS']='1'; sys.dont_write_bytecode=True; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../rigor')
import numpy as np
from numpy.polynomial import chebyshev as Ch, legendre as Le
from rt import load_refa
mu,C=load_refa(H+'/../rigor/ref/RefA.dat'); M,N=C[0].shape; W=np.outer(np.where(np.arange(M)==0,1,2),np.where(np.arange(N)==0,1,2))
def ev(c,t,x): return ((np.exp(.5j*np.outer(t,np.arange(M)))@(c*W))*np.cos(np.outer(np.arange(N),np.arccos(x))).T).sum(1).real
def back(sg,s):
    """rho=R/X, mh=2m/r at |u|=1"""
    s=np.atleast_1d(s).astype(float); X=s/2; T=-(2-s)/2; xi=np.minimum(X/-T,1); tau=sg-np.log(-T)/mu
    a,b,B=ev(C[0],tau,xi),ev(C[1],tau,xi),-ev(C[1],tau,-xi); q=mu+xi*(a-b-B)/2
    return mu/q, 1-(mu-xi*B)*(mu-xi*b)/q**2
def cheb(f,n=60):
    """coefficients in the Chebyshev variable 2s-1 of a function on [0,1]"""
    x=np.cos(np.pi*(np.arange(n)+.5)/n); return Ch.chebfit(x,f((x+1)/2),n-1)
def basis(N):
    """Legendre basis of g=F''' and its integrals from s=0, as Legendre coefficient arrays in y=2s-1 (columns)"""
    g=np.diag(np.sqrt(2*np.arange(N)+1.)); out=[g]
    for k in range(3): out.append(Le.legint(out[-1],lbnd=-1,axis=0)/2)
    return out
if __name__=='__main__':
    for sg in (0,1.5,3,4.5):
        r,m=back(sg,np.linspace(0,1,9)); print(sg,'rho',r.round(3),'mh',m.round(3))
        c=cheb(lambda s:back(sg,s)[0]); print('tail',abs(c[[20,30,40,50]]))
