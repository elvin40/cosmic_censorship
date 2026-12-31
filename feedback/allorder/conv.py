# is W convex in the covariance H (all symmetric directions)? fourth order: maximize E12^2/(4 E11 E22) over two fields, and minimize W4 on signed combinations of 3 fields
import numpy as np,sys,time
from multiprocessing import get_context
from mser import *
from mixed3 import basis
def Emat(H,v):
    n=len(H);d=[W(v,H[i],[1.],3)[2] for i in range(n)];E=np.diag(d).astype(float)
    for i in range(n):
        for j in range(i): E[i,j]=E[j,i]=mixed(v,H[[i,j]],2)/2
    return E
def val(X,B,v,n):
    E=Emat(X.reshape(n,-1)@B,v);d=np.sqrt(np.diag(E));return np.linalg.eigvalsh(E/np.outer(d,d))[0]
def job(a):
    kind,n,seed,it,N=a;p=2. if kind=='log1' else 1.;v=grid(N,p) if kind!='log0' else np.linspace(0,1,N)**2.;rng=np.random.default_rng(seed);B=basis(kind,8,v)
    x=rng.standard_normal(n*8);f=val(x,B,v,n);s=.5;f0=f
    for _ in range(it):
        y=x+s*np.linalg.norm(x)/np.sqrt(len(x))*rng.standard_normal(len(x))*(rng.random(len(x))<.4);g=val(y,B,v,n)
        if g<f: x,f=y,g;s*=1.5
        else: s*=.92
        s=max(s,1e-3)
    return kind,n,seed,f0,f,x
if __name__=='__main__':
    n,it,N=map(int,sys.argv[1:4]);t=time.time()
    with get_context('fork').Pool(6) as P:
        for r in P.imap_unordered(job,[(k,n,s,it,N) for k in ('cos','poly','step','log1','log0') for s in range(2)]):
            print(*r[:3],'start %.4f end %.4f'%r[3:5],'%.0fs'%(time.time()-t),flush=True)
