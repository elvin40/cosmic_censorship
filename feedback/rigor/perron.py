"""4x4 matrix of l1 norms (output field d', input field d) of O^-1 A on unit vectors at (m0,n0); its Perron root = best column norm over constant weights of the four fields. Floating point. args: sol M N k1 k2"""
import sys
from rt import *
from spec import load
def mat(mu,C,m0,n0,k1,k2):
    M,N=m0+C.shape[1]+1,n0+C.shape[2]+1; s=RT(M,N); f=s.grid(pad(C,M,N)); lw=np.log(np.where(s.m==0,1,2)*np.where(s.n==0,1,2))+s.m*np.log(k1)+s.n*np.log(k2); R=np.zeros((4,4))
    for d in range(4):
        m=m0+((m0%2==0)==(d==3)); n=n0+(d==0 and n0%2==0)
        for ph in ((1,) if m==0 else (1,1j)): e=np.zeros((4,M,N),complex); e[d,m,n]=ph; R[:,d]=np.maximum(R[:,d],(cab(s.Oinv(mu,s.A(mu,f,e)))*np.exp(lw-lw[m,n])).sum((1,2)))
    return R
mu,C=load(sys.argv[1]); C=C[:,:int(sys.argv[2]),:int(sys.argv[3])]; k1=float(sys.argv[4])
for k2 in (map(float,sys.argv[5:]) if __name__=="__main__" else ()): print(sys.argv[1],'k1',k1,'k2',k2,{p:round(max(abs(np.linalg.eigvals(mat(mu,C,*p,k1,k2)))),3) for p in ((0,400),(0,800),(60,60),(200,0),(200,300),(200,600),(400,600))},flush=True)
