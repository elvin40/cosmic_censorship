"""Shared: Gram matrices of candidate norms on dh modulo constants, projection modulo time translation, circular cones about the amplitude axis.
Q_c(f)=<h,f>^2-c^2|h|^2|f|^2 (c=cosine of the half-angle). Invariance over a map P: exists t>0 with P'Q'P-tQ>=0."""
import sys,os; H1=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H1+'/../cone_search',H1+'/../smooth_case']; sys.dont_write_bytecode=True
from base import *; import scipy.linalg as sl
_y,_w=np.polynomial.legendre.leggauss(160); YQ,WQ=(_y+1)/2,_w/2
CS=(.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95)
def grams(o,h):
    M=o.N; Ev=o.ev(np.eye(M),YQ); Dy=Ev@o.D; Th=Ev@(np.eye(M)-o.A); b,g,gb=o.geo(h); gy=Ev@g; G=lambda X,w:X.T@((WQ*w)[:,None]*X); r={}
    r['h_x^2']=G(Dy,1+0*YQ); r['(1-x)h_x^2']=G(Dy,1-YQ); r['(1-x)^2 h_x^2']=G(Dy,(1-YQ)**2)
    r['theta^2']=G(Th,1+0*YQ); r['g theta^2']=G(Th,gy)
    s,ws=np.polynomial.laguerre.laggauss(24); S=0                      # int ds Theta(h(1-(1-x)e^{-s})), s=laguerre/1, integrand ~e^{-2s}
    for a,b_ in zip(s/2,ws/2*np.exp(s)):
        X=Ev-0; Z=o.ev(np.eye(M),1-(1-o.x)*np.exp(-a)); X=Ev@(np.eye(M)-o.A)@Z; S=S+b_*G(X,1+0*YQ)
    r['ray-integrated theta^2']=S
    return r
def reduced(N,ker):                              # basis Z, N-orthonormal, of the N-orthogonal complement of ker (constants have norm 0)
    M=len(N); K=np.array(ker).T; C=K if K.size else np.zeros((M,0)); Bs=BAS(M)
    if C.size: C=C/np.sqrt(np.einsum('ij,ij->j',C,N@C)); Bs=Bs-C@np.linalg.solve(C.T@N@C,C.T@N@Bs)
    g=Bs.T@N@Bs; e,U=np.linalg.eigh((g+g.T)/2); k=e>1e-9*e.max(); return Bs@U[:,k]/np.sqrt(e[k])
DEG=20
def BAS(M): x=0.5*(1-np.cos(np.pi*np.arange(M)/(M-1))); return np.polynomial.chebyshev.chebvander(2*x-1,DEG)[:,1:]
def coords(N,Z,C,f): return Z.T@N@f              # N-orthogonal coordinates (projects)
