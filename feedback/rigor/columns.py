"""Norm of the columns O^-1 A e / e in the weighted l1 norm for unit vectors e at (field d, m0, n0), floating point. Shows where the high-frequency part becomes a contraction. args: sol|refa k1 k2 [M N of the reference]"""
import sys
from rt import *
from spec import load
def col(mu,C,d,m0,n0,k1,k2):
    M,N=m0+C.shape[1],n0+C.shape[2]; s=RT(M,N); f=s.grid(pad(C,M,N)); w=weights(M,N,k1,k2); lw=np.log(np.where(s.m==0,1,2)*np.where(s.n==0,1,2))+s.m*np.log(k1)+s.n*np.log(k2); r=[]
    for ph in ((1,) if m0==0 else (1,1j)):
        e=np.zeros((4,M,N),complex); e[d,m0,n0]=ph; Y=s.Oinv(mu,s.A(mu,f,e)); r.append((cab(Y)*np.exp(lw-lw[m0,n0])).sum())
    return max(r)
def cols(mu,C,m0,n0,k1,k2):
    r=[]
    for d in range(4):
        m,n=m0,n0
        if (m%2==0)==(d==3): m+=1
        if d==0 and n%2==0: n+=1
        r.append(col(mu,C,d,m,n,k1,k2))
    return r
if __name__=='__main__':
    mu,C=load(sys.argv[1]); k1,k2=float(eval(sys.argv[2])),float(sys.argv[3]); C=C[:,:int(sys.argv[4]),:int(sys.argv[5])]; print(sys.argv[1],'k1 %.4f k2 %.3f'%(k1,k2),'|w|',np.round(norm(C,k1,k2),1),'|O^-1| bound',2/mu*(1+1/k2)/(1-1/k2))
    for m0,n0 in ((0,100),(0,200),(0,400),(50,0),(100,0),(200,0),(100,200),(100,400),(200,400)): print('  m,n=(%d,%d)'%(m0,n0),np.round(cols(mu,C,m0,n0,k1,k2),3),flush=True)
