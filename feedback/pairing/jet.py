"""Exact first and second derivatives of the discrete K(V;h) (scheme of dn.py) by truncated Taylor arithmetic: run(v,h,d) -> K0,K1,K2 with K(h+t d)=K0+K1 t+K2 t^2+...
main: smallest generalized eigenvalue against the weak-field form Hess K2 of (i) Hess K, (ii) Hess K - dK dK^T (concavity of e^{-K}). Span: 15 cosines and h. jet.log"""
import numpy as np,numba as nb,scipy.linalg as sl,sys
def mul(a,b): return (a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0])
def add(a,b): return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
def sc(a,x): return (a[0]*x,a[1]*x,a[2]*x)
def ex(a): e=np.exp(a[0]);return (e,e*a[1],e*(a[2]+a[1]*a[1]/2))
def inv(a): i=1/a[0];return (i,-a[1]*i*i,(a[1]*a[1]*i-a[2])*i*i)
mul,add,sc,ex,inv=[nb.njit(inline='always',error_model='numpy')(f) for f in (mul,add,sc,ex,inv)]
@nb.njit(cache=True,error_model='numpy')
def rhs(v,h,K,i,N,kd,F):
    T=lambda A,j:(A[0,j],A[1,j],A[2,j]);ec=ex(sc(T(K,i),-1.));lp=ec;o=(0.,0.,0.);r=I=L=Q=qp=tg=o;hp=T(h,i);kd[:,i]=0;F[:,i]=0
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=ex(sc(T(K,j),-1.));dr=sc(add(l,lp),d/2);r=add(r,dr);hj=T(h,j);I=add(I,sc(mul(dr,add(hj,hp)),.5));ri=inv(r);t=add(hj,sc(mul(I,ri),-1.));t2=mul(t,t);q=mul(t2,ri)
        L=add(L,sc(mul(dr,add(q,qp)),.5));gt=mul(t2,ex(L));Q=add(Q,sc(mul(dr,add(gt,tg)),.5));k=mul(ec,mul(Q,mul(ri,ri)));f=mul(k,t)
        for z in range(3): kd[z,j]=k[z];F[z,j]=f[z]
        lp=l;hp=hj;qp=q;tg=gt
@nb.njit(cache=True,error_model='numpy')
def run(v,h0,d0):
    N=len(v);h=np.zeros((3,N));h[0]=h0;h[1]=d0;K=np.zeros((3,N));C=np.zeros((3,N));a=np.zeros((3,N));b=np.zeros((3,N));c=np.zeros((3,N));e=np.zeros((3,N))
    for i in range(N-1):
        rhs(v,h,K,i,N,a,b);d=v[i+1]-v[i];rhs(v,h+d*b,K+d*a,i+1,N,c,e)
        for z in range(3):
            for j in range(i+1,N): h[z,j]+=d*(b[z,j]+e[z,j])/2;K[z,j]+=d*(a[z,j]+c[z,j])/2
        C[:,i+1]=K[:,i+1]
    return C
def hess(v,h,B,J):
    n=len(B);S=[run(v,h,b)[:,J] for b in B];H=np.zeros((len(J),n,n));g=np.array([s[1] for s in S]).T
    for i in range(n):
        H[:,i,i]=2*S[i][2]
        for j in range(i): H[:,i,j]=H[:,j,i]=run(v,h,B[i]+B[j])[2][J]-S[i][2]-S[j][2]
    return H,g,S[0][0]
def job(a):
    k,x,N=a;R,f=EL.L()[k];v0=np.linspace(0,R,801);h0=f(v0+1e-300);c=v0[dn.run(v0,h0*EL.thr(v0,h0)*1.001)[1]-1]
    v=dn.grid(R,N,c,1e-2,.5);h=f(v+1e-300);h=h*EL.thr(v,h,1e-11)*x;p=np.abs(h).max();B=np.array([p*np.cos(np.pi*i*v/R) for i in range(1,16)]+[h]);J=np.unique(np.r_[np.linspace(N//4,N-1,8).astype(int),np.searchsorted(v,c*np.array([.9,.97,.999,1.03])).clip(0,N-1)])
    H,g,K0=hess(v,h,B,J);W,_,_=hess(v,0*h,B,J);m=[]
    for q in range(len(J)):
        w,U=sl.eigh(W[q]);T=U[:,w>1e-6*w[-1]];T=T/np.sqrt(w[w>1e-6*w[-1]]);m.append([sl.eigvalsh(T.T@A@T)[0] for A in (H[q],H[q]-np.outer(g[q],g[q]))]+[v[J[q]],K0[q]])
    m=np.array(m);i,j=np.argmin(m[:,0]),np.argmin(m[:,1]);return '%s s/s* %g N %d v* %.3f: Hess K: min %.4f at V %.3f K %.3g | Hess K - dK dK: min %.4f at V %.3f K %.3g | V=R: %.4f %.4f'%(k,x,N,c,m[i,0],m[i,2],m[i,3],m[j,1],m[j,2],m[j,3],m[-1,0],m[-1,1])
import ev_lines as EL,dn
from multiprocessing import get_context
if __name__=='__main__':
    v=np.linspace(0,4,801);h=EL.L()['rand1'][1](v+1e-300);h*=.9*EL.thr(v,h);d=np.cos(v);C=run(v,h,d);e=1e-4;P,M=[dn.run(v,h+s*d)[2] for s in (e,-e)];z=dn.run(v,h)[2];print('check against differences: K %.1e K1 %.1e K2 %.1e (sizes %.3g %.3g %.3g)'%(np.abs(C[0]-z)[1:].max(),np.abs(C[1]-(P-M)/2/e)[1:].max(),np.abs(C[2]-(P+M-2*z)/2/e/e)[1:].max(),*np.abs(C).max(1)),flush=True)
    with get_context('fork').Pool(4) as P:
        for r in P.imap(job,[(k,x,N) for N in (300,600) for k in EL.L() for x in (.5,.9,.99,.999,.9999)]): print(r,flush=True)
