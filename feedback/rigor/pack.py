"""refined pkl -> ref pack (npz): correctly rounded doubles of w and a=(DO+S Gamma_1)w, mu; exact rationals are rounded once (relative error 2^-53). args: sol.pkl out.npz"""
import sys,pickle
from exact import *
def a_exact(w):
    M,N=w[0][0].shape; n=np.array(range(N),object)
    def da(x,p):
        k=n*x; T=np.zeros_like(k)
        for r in range(p): T[:,r::p]=np.cumsum(k[:,r::p][:,::-1],1,dtype=object)[:,::-1]
        return x+2*T-k
    def dx(x):
        o=np.zeros_like(x)
        for k in range(N-2,-1,-1): o[:,k]=2*x[:,k+1]-(o[:,k+2] if k+2<N else 0)
        return o
    P=lambda x:x*(1-2*(n%2)); g=[lambda j:0,lambda j:dx(w[0][j]+w[1][j]-P(w[1][j])),lambda j:dx(-w[0][j]),lambda j:dx(w[3][j]-P(w[3][j]))]
    return [[da(w[i][j],2 if i==0 else 1)+g[i](j) for j in (0,1)] for i in range(4)]
if __name__=='__main__':
    d=pickle.load(open(sys.argv[1],'rb')); e=d['e']; f=np.vectorize(lambda x:float(Fr(int(x),2**e)),otypes=[float]); w=d['w']; A=a_exact(w); c=lambda X:np.array([f(p[0])+1j*f(p[1]) for p in X]); C,Aa=c(w),c(A); np.savez_compressed(sys.argv[2],mu=float(Fr(d['mu'],2**e)),w=C,a=Aa)
    mu=float(Fr(d['mu'],2**e)); s=RT(*C.shape[1:]); print('check a',abs(Aa-s.DO(C)-s.G1(C)).max())
