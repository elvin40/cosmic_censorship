"""As e1int.py, grid and bumps clustered (asinh) at the label cone y with core eps=.3(1-y): resolves scales below 1-y."""
import sys;sys.path.append('../order_proof')
from adv import *
from dn import grid as g2
import time
def setup(y,N,n,fr=.75,ep=.3):
    d=1-y;v=g2(1.,N,y,ep*d,fr);x=np.linspace(0,1,N);j=np.abs(v-y).argmin();cs=np.linspace(0.01,1,n);w=1.1/(n-1)
    X=np.array([np.exp(-((x-c)/w)**2) for c in cs]);li=np.array([j]);lj=np.array([N-1]);B=mats(resp(v,0*X[:1],X,li,lj)[2],n)[0];e,U=np.linalg.eigh(B);k=e>1e-7*e[-1];return v,X,li,lj,B,U[:,k]/np.sqrt(e[k])
def half(st,c,s=.05):
    v,X,li,lj,B,V=st;c=c/np.sqrt(c@B@c);h=c@X;a=s/np.abs(h).max();_,K,kk=resp(v,a*h[None],X,li,lj);E=(np.exp(-K[0])*mats(kk,len(X))[0]-B)/a**2;l,Q=np.linalg.eigh(V.T@E@V);return l[0],V@Q[:,0],c
def best(st,seeds=4,iters=25):
    b=(9e9,)
    for q in range(seeds):
        c=st[5]@np.random.default_rng(q).normal(size=st[5].shape[1]);old=9e9
        for _ in range(iters):
            l,f,c0=half(st,c)
            if l<b[0]: b=(l,f,c0)
            if abs(l-old)<1e-5: break
            old=l;c=f
    return b
def value(y,N,n,f,h,s=.05):
    st=setup(y,N,n);v,X,li,lj,B,V=st;F=f@X;H=h@X;a=s/np.abs(H).max();_,K,k=resp(v,a*H[None],F[None],li,lj);k0=resp(v,0*H[None],F[None],li,lj)[2][0,0];h0=resp(v,0*H[None],H[None],li,lj)[2][0,0];return (np.exp(-K[0])*k[0,0]-k0)/a**2/k0/h0
if __name__=='__main__':
    for y in (.99,.97,.9,.8):
        for n in (10,16,22):
            t=time.time();b=best(setup(y,161,n),3);print('y',y,'n',n,'min %.4f'%b[0],'same functions on N=161,321,641,1281:',np.round([value(y,N,n,b[1],b[2]) for N in (161,321,641,1281)],4),'%.0fs'%(time.time()-t),flush=True)
