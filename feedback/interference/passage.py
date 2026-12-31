"""Passage of a spin-2 wave through a regular center of Minkowski space. h_ij(t,x)=int_{S^2} g(n'.x-t) A_ij(n') dn' solves box h=0, div h=0, tr h=0
if A(n') is transverse trace-free with respect to n'.  Compare the strain on the ray x=(-r+..)n (before) and x=(r+..)n (after)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
g=lambda s:(4*s**2-2)*np.exp(-s**2); G=lambda s:-2*s*np.exp(-s**2)      # G'=g, G(+-inf)=0
rng=np.random.default_rng(0)
def frame(n):
    a=np.array([.3,.5,.81]);a/=np.linalg.norm(a);e1=np.cross(np.broadcast_to(a,n.shape),n);return e1,np.cross(n,e1)     # used only through projectors
def harm(l,kind):                                             # tensor harmonic of degree l from a random symmetric trace-free tensor (l=2,3)
    if l==2:
        Q=rng.normal(size=(3,3));Q=Q+Q.T;Q-=np.eye(3)*np.trace(Q)/3; M=lambda n:np.broadcast_to(Q,(len(n),3,3))
    else:
        T=rng.normal(size=(3,)*3);T=sum(T.transpose(p) for p in [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)]);v=np.einsum('iik->k',T)/5
        I=np.eye(3);T=T-np.einsum('ij,k->ijk',I,v)-np.einsum('ik,j->ijk',I,v)-np.einsum('jk,i->ijk',I,v); M=lambda n:np.einsum('ijk,ak->aij',T,n)
    def A(n):
        P=np.eye(3)-n[:,:,None]*n[:,None,:]; m=P@M(n)@P; m=m-P*np.trace(m,axis1=1,axis2=2)[:,None,None]/2
        if kind=='M': eps=np.zeros((3,3,3));eps[0,1,2]=eps[1,2,0]=eps[2,0,1]=1;eps[0,2,1]=eps[2,1,0]=eps[1,0,2]=-1; m=np.einsum('iab,xa,xbj->xij',eps,n,m)
        return m
    return A
n0=np.array([.48,.6,.64]); e1=np.array([.8,0,-.6]);e2=np.cross(n0,e1)
def h(A,t,x,N=1200,Np=24):                                     # quadrature with pole n0; x parallel to n0
    c,w=leggauss(N);p=np.arange(Np)*2*np.pi/Np;C,F=np.meshgrid(c,p,indexing='ij');S=np.sqrt(1-C**2)
    n=(C[...,None]*n0+(S*np.cos(F))[...,None]*e1+(S*np.sin(F))[...,None]*e2).reshape(-1,3);W=np.repeat(w,Np)*2*np.pi/Np
    return np.einsum('a,aij->ij',W*g(n@x-t),A(n))
if __name__=="__main__":
    u=.6
    for l in (2,3):
        for kind in 'EM':
            A=harm(l,kind);a0=A(n0[None])[0];e=e1+1j*e2;hel=lambda m:np.array([e@m@e,e.conj()@m@e.conj()]);dev=[]
            for r in (60.,120.,240.):
                q=hel(h(A,r+u,r*n0,2400))/hel(h(A,-r+u,-r*n0,2400));dev.append(abs(q+1).max())       # same ray, same retarded time
            par=np.sum(A(-n0[None])[0]*a0)/np.sum(a0*a0)
            print(l,kind,"after/before along the ray (two helicity components), r=240:",np.round(q,4)," |ratio+1| at r=60,120,240:",np.round(dev,4)," fixed-angle factor %+d"%(-round(par)))
            assert dev[2]<.05 and dev[1]/dev[2]>1.8
