"""Eigenvalues of -L(0) near 0 (roots s of L(0)+s, L(0)=O_mu+A) by dense LU and inverse iteration. NOT rigorous. args: sol.npz|refa M N [M N ...]"""
import sys
from rt import *
import scipy.linalg as sl
from scipy.sparse.linalg import eigs
def dense(s,mu,C,pre=True,batch=64):
    """matrix of x -> O^-1 A x (or L x) on the real unknowns"""
    f=s.grid(C); D=np.empty((s.size,s.size)); 
    for j in range(s.size):
        e=np.zeros(s.size); e[j]=1; X=s.unpack(e); Y=s.A(mu,f,X); D[:,j]=s.pack(s.Oinv(mu,Y) if pre else Y+s.O(mu,X))
    return D
def load(a):
    if a=='refa': return load_refa()
    z=np.load(a); return float(z['mu']),z['C']
if __name__=='__main__':
    mu,C=load(sys.argv[1]); b=list(map(int,sys.argv[2:]))
    for M,N in zip(b[::2],b[1::2]):
        s=RT(M,N); D=pad(C,M,N); m1,D=s.newton(mu,D,verb=False,it=5); L=dense(s,m1,D,False); lu=sl.lu_factor(L-.013*np.eye(s.size)); g=L.shape[0]
        w,v=eigs(LinearOperator((g,g),matvec=lambda x:sl.lu_solve(lu,x),dtype=float),k=14); r=-(.013+1/w); o=np.argsort(abs(r)); K=s.K(m1,D); print(M,N,'size',s.size,'2K %.10f'%(2*K),'mu %.10f'%m1)
        for i in o:   # constraint residual K = Omega_2sharp and odd part etc. not computed; compare with mu
            if r[i].imag>=0: print('   s = %.8f %+.6fi   rate 2 pi s/K = %.6f'%(r[i].real,r[i].imag,2*np.pi*r[i].real/K))
