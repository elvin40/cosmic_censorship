"""Shared. State variable on a slice u=const inside the past cone, x=r/r_c:
w = phi_u*dphi_x - phi_ux*dphi  [ (g V)_x = r_c^2 x^2 w ; w=0 iff time translation ], phi_u scaled by r_c.
W: dh -> w.  R: w -> dh in the gauge dphi(0)=0 (needs phi_u != 0 on the slice).  Phat = W P R acts on perturbations modulo translation."""
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0+'/../floquet_count'); sys.dont_write_bytecode=True
os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4')
from common import *
def wmaps(o,h):
    ph,pr,pu,A,g,gb,mu=bgf(o,h,1.); pux=o.D@pu; x=o.x
    W=pu[:,None]*o.B-pux[:,None]*o.A               # B: h -> phi_x, A: h -> phi
    F=pu[:,None]*(o.J/(pu**2)[None,:]); R=F+x[:,None]*(np.diag(1/pu)+(pux/pu)[:,None]*F)
    return W,R,pu,pux,g,gb
def kit(B,S,T,M,**k):
    P,C,h,R0,u,t=hmap(B,S,T,M,**k); o=C.o; W,R,pu,pux,g,gb=wmaps(o,h); return dict(P=P,o=o,h=h,rc=R0,u=u,T=t,W=W,R=R,pu=pu,pux=pux,g=g,gb=gb,Ph=W@P@R)
def lead(A,k=0):
    w,X=np.linalg.eig(A); o=np.argsort(-abs(w)); return w[o],X[:,o]
