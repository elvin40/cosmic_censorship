"""Test: w/sigma = int e^(sigma l) dmu(l), mu>=0 on [0,inf) <=> m_k=k! c_(k+1) is a Stieltjes moment sequence. Smallest eigenvalue of the scaled Hankel matrices (m_(i+j)), (m_(i+j+1)), scaled to unit diagonal, sizes 2 and 3."""
from taylor import *;from math import factorial
def hk(W):
    """W (..., n) coefficients c1..c6"""
    m=np.stack([factorial(k)*W[...,k] for k in range(W.shape[-1])],-1);o=[]
    for sh in (0,1):
        for d in (2,3):
            if sh+2*d-2>=m.shape[-1]: continue
            H=np.stack([np.stack([m[...,i+j+sh] for j in range(d)],-1) for i in range(d)],-2);D=np.sqrt(np.abs(np.einsum('...ii->...i',H)));o.append(np.linalg.eigvalsh(H/D[...,None]/D[...,None,:])[...,0]*np.where(np.min(np.einsum('...ii->...i',H),-1)>0,1,-1)*1.)
    return o           # H0 2x2 (c1..c3), H0 3x3 (c1..c5), H1 2x2 (c2..c4), H1 3x3 (c2..c6)
if __name__=='__main__':
    for nm,(gr,f) in data().items():
        for N in (241,481):
            v,vp=gr(N);h=f(v)-f(v)[0]
            if N==241: s=thr(v,vp,h)
            W=np.moveaxis(wser(v,vp,s*h,6),1,-1);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=12*(N-1)//240;M=(i>=g)&(j>=i+g)&(W[...,0]>1e-8);I,J=np.nonzero(M);o=[]
            for q in hk(W[I,J]): k=np.nanargmin(q);o.append('%.2e(%.2f,%.2f)'%(q[k],v[2*I[k]],v[J[k]]))
            E=wser(v,vp,s*h,6,0).T;m=(np.arange(len(E))>=g)&(E[:,0]>1e-8);a=['%.2e'%np.nanmin(q) for q in hk(E[m])]
            print('%-28s N %d arrival'%(nm[:28],N),*a,'| interior',*o,flush=True)
