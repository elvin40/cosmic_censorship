# search for a negative value of the coefficient of a1 a2 (a3) in W for independent fields, normalized by products of K2
import numpy as np,sys,time
from multiprocessing import get_context
from mser import *
def basis(kind,m,v):
    if kind=='cos': return np.array([np.cos(np.pi*k*v) for k in range(1,m+1)])
    if kind=='poly': return np.array([v**k for k in range(1,m+1)])
    if kind=='step': return np.array([np.tanh((v-c)/.04) for c in np.linspace(.03,.97,m)])
    if kind=='log1': return np.array([np.cos(k*np.pi*np.log(1-v+3e-3)/np.log(3e-3)) for k in range(1,m+1)])
    if kind=='log0': return np.array([np.cos(k*np.pi*np.log(v+3e-3)/np.log(3e-3)) for k in range(1,m+1)])
def val(X,B,v,n):
    H=X.reshape(n,-1)@B;k=[W(v,H[i],[1.],2)[1] for i in range(n)]
    return mixed(v,H,n)/np.prod(k)
def job(a):
    kind,n,seed,it,N=a;p=2. if kind=='log1' else 1.;v=grid(N,p) if kind!='log0' else 1-grid(N,2.)[::-1];rng=np.random.default_rng(seed);B=basis(kind,8,v)
    x=rng.standard_normal(n*8);f=val(x,B,v,n);s=.5;f0=f
    for _ in range(it):   # (1+1)-ES
        y=x+s*np.linalg.norm(x)/np.sqrt(len(x))*rng.standard_normal(len(x))*(rng.random(len(x))<.4);g=val(y,B,v,n)
        if g<f: x,f=y,g;s*=1.5
        else: s*=.92
        s=max(s,1e-3)
    v2=1-(1-np.linspace(0,1,2*N-1))**p if kind!='log0' else np.linspace(0,1,2*N-1)**2.
    return kind,n,seed,f0,f,val(x,basis(kind,8,v2),v2,n),x
if __name__=='__main__':
    n,it,N=map(int,sys.argv[1:4]);t=time.time()
    with get_context('fork').Pool(6) as P:
        for r in P.imap_unordered(job,[(k,n,s,it,N) for k in ('cos','poly','step','log1','log0') for s in range(4)]):
            print(*r[:3],'start %.4f end %.4f refined %.4f'%r[3:6],'%.0fs'%(time.time()-t),flush=True);np.save('m%d_%s_%d.npy'%(n,r[0],r[2]),r[6])
