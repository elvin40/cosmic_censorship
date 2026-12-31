"""Backgrounds with complex time and complex x (read-only access to the stored states).
h(sigma,x)=sum_k c_k(x) exp(i pi k sigma), sigma=t/H, k odd for zero drift (period 2 in sigma), all k even for loops/drift handled by the same series with sign sg."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); F=D+'/..'; sys.path[:0]=[D,F+'/cone_long_period',F+'/ladder']
import numpy as np, solver
Ch=np.polynomial.chebyshev
PATHS=dict(s1='center_tools/st/s1C',s1B='center_tools/st/s1B',s2='cone_long_period/st/s2B',s2C='center_tools/st/s2C',s3='cone_long_period/st/s3B',s4='cone_long_period/st/s4C',s5='cone_long_period/st/s5B',s3A='cone_long_period/st/s3A',s4B='cone_long_period/st/s4B',s5A='cone_long_period/st/s5A',s2A='cone_long_period/st/s2A')
class Bg:
    """sol: solver object; c: Fourier coefficients (nk,nx)"""
    def __init__(b,nm,nt=None):
        b.nm=nm
        if nm in PATHS:
            s,h,H=solver.load(F+'/'+PATHS[nm]); b.sg=float(np.load(F+'/'+PATHS[nm]+'.npz')['sg']); b.o=s.o; b.H=H; nt=nt or 1024; q=np.arange(nt)/nt; X=s.at(h,q)
        else:                                          # loops of the controls, on the element grid of domination/loops.py
            sys.path[:0]=[F+'/domination']; import loops; nt=nt or 512; g=loops.Grid(5,16,4); b.o=g.o; b.H=loops.H; b.sg=-1.; g.tm=np.arange(nt)/nt; h0=np.real(np.exp(1j*np.pi*np.outer(g.tm,loops.kf))@loops.cf)@Ch.chebvander(2*g.o.x-1,loops.nx0-1).T
            if nm=='half': X=.5*h0
            elif nm=='sol1cheb': X=h0
            else:
                f,m=dict(loop3=(F+'/domination/data/loop3.npz',28),loopb=(F+'/cone_from_equation/data/loopb_-1.npz',14))[nm]; X=h0+g.basis(np.load(f)['p'],m,12)
        b.x=b.o.x; b.nx=len(b.x); b.k=np.fft.fftfreq(2*nt,1/(2*nt)); b.c=np.fft.fft(np.vstack([X,b.sg*X]),axis=0)/(2*nt); keep=abs(b.k)<nt*.9; b.k,b.c=b.k[keep],b.c[keep]; b.X=X; b.nt=nt
    def trunc(b,K): m=abs(b.k)<=K; b.k,b.c=b.k[m],b.c[m]; return b
    def at(b,sig): return np.exp(1j*np.pi*np.outer(np.atleast_1d(sig),b.k))@b.c         # values on the nodes at complex sigma
    def ev(b,x):
        """interpolation matrix to complex points x: polynomial of the element that contains Re of the point"""
        o=b.o; x=np.atleast_1d(np.asarray(x,complex)); y=np.arcsinh(x/o.eps); r=np.clip(y.real,0,o.br[-1]*(1-1e-15)); e=np.clip(np.searchsorted(o.br,r,side='right')-1,0,o.ne-1); E=np.zeros((len(x),b.nx),complex); k=o.k
        for i in range(len(x)):
            z=(y[i]-o.br[e[i]])/(o.br[e[i]+1]-o.br[e[i]]); d=z-o.z; j=np.where(abs(d)<1e-14)[0]
            if len(j): E[i,e[i]*(k-1)+j[0]]=1
            else: w=o.bw/d; E[i,e[i]*(k-1):e[i]*(k-1)+k]=w/w.sum()
        return E
    def rhoc(b,n=2000):
        """core radius rho_c(t)=e^t int_t^inf B(s,0)e^{-s} ds on n uniform times (convention of CONE_FROM_EQUATION; twice that of CONE_THEOREM)"""
        q=np.arange(n)/n; B0=b.o.fields(b.at(q).real)[2][:,0]; t=q*b.H; w=B0*np.exp(-t)*b.H/n; I=np.r_[0,np.cumsum((w+np.r_[w[1:],w[0]*np.exp(-b.H)])/2)]; return t,(I[-1]/(1-np.exp(-b.H))-I[:-1])*np.exp(t)
