"""Minimum of E1/(K2 K2) at the label (1-d,1), logarithmic grid at the last ray, n bumps in the grid coordinate; then the same functions on finer grids. usage e1ray.py d n S N"""
from e1int2 import *
def setupr(d,N,n,S):
    x,v=grid('ray',N,S);j=np.abs(1-v-d).argmin();cs=np.linspace(.01,1,n);w=1.2/(n-1);X=np.array([np.exp(-((x-c)/w)**2) for c in cs]);li=np.array([j]);lj=np.array([N-1]);B=mats(resp(v,0*X[:1],X,li,lj)[2],n)[0];e,U=np.linalg.eigh(B);k=e>1e-8*e[-1];return v,X,li,lj,B,U[:,k]/np.sqrt(e[k])
def val(st,f,h,s=.05):
    v,X,li,lj,B,V=st;F=f@X;H=h@X;a=s/np.abs(H).max();_,K,k=resp(v,a*H[None],F[None],li,lj);z=0*H[None];return (np.exp(-K[0])*k[0,0]-resp(v,z,F[None],li,lj)[2][0,0])/a**2/resp(v,z,F[None],li,lj)[2][0,0]/resp(v,z,H[None],li,lj)[2][0,0],v[li[0]]
if __name__=='__main__':
    d,n,S,N=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();b=best(setupr(d,N,n,S),3,30);c=b[1]/np.abs(b[1]).max();print('d',d,'n',n,'S',S,'N',N,'min %.5f'%b[0],'f=h? cos %.4f'%(b[1]@setupr(d,N,n,S)[4]@b[2]),'finer:',[tuple(round(float(z),5) for z in val(setupr(d,M,n,S),b[1],b[2])) for M in (2*N-1,4*N-3)],'%.0fs'%(time.time()-t),flush=True);np.save('e1ray_%g_%d_%g_%d.npy'%(d,n,S,N),np.array([b[1],b[2]]))
