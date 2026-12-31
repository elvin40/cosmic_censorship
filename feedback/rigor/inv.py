"""Weighted l1 norm of U^-1 (RT's operator U, finite section M x N), floating point, NOT rigorous. args: sol|refa M N k1 k2 [k2 ...]"""
import sys,time
from rt import *
from spec import load
import scipy.linalg as sl
def build(s,mu,C):
    f=s.grid(C); n=s.size; T=np.empty((n,n)); ig=np.flatnonzero(s.pack(np.array([0*s.mask[0]]*3+[(s.m==1)&(s.n==0)]).astype(complex)))[0]
    for j in range(n): e=np.zeros(n); e[j]=1; T[:,j]=s.pack(s.Oinv(mu,s.A(mu,f,s.unpack(e))))
    T[np.arange(n),np.arange(n)]+=1; T[:,ig]=s.pack(s.Oinv(mu,s.DO(C)+s.G1(C))); return T,ig
if __name__=='__main__':
    mu,C=load(sys.argv[1]); M,N=int(sys.argv[2]),int(sys.argv[3]); k1=float(eval(sys.argv[4])); s=RT(M,N); t=time.time(); U,ig=build(s,mu,s.proj(pad(C,M,N))); print(sys.argv[1],M,N,'size',s.size,'build %.0f s'%(time.time()-t),flush=True)
    V=sl.inv(U,overwrite_a=True); mm=np.broadcast_to(s.m,(4,M,N)); nn=np.broadcast_to(s.n,(4,M,N)); q=np.broadcast_to(np.where(s.m==0,1,2)*np.where(s.n==0,1,2),(4,M,N)); p=lambda X:np.r_[X[s.mre],X[s.mim]]; print('  inverse %.0f s'%(time.time()-t),flush=True); V=abs(V)
    for k2 in map(float,sys.argv[5:]):
        w=p(q*k1**mm*k2**nn); wo=w.copy(); wo[ig]=1.; c=(wo@V)/w; j=np.argmax(c); print('  k2 %.3f |U^-1| = %.4g at field %d m %d n %d ; without the row of mu %.4g; median column %.3g'%(k2,c[j],p(np.broadcast_to(np.arange(4)[:,None,None],(4,M,N)))[j],p(mm)[j],p(nn)[j],((w@V-w[ig]*V[ig])/w).max(),np.median(c)),flush=True)
