# Psi(kappa)= sup of -DK2[X]/k_V over profiles with K2=kappa (exact K2 scaling by amplitude)
import numpy as np,sys,time
from multiprocessing import get_context
from onecone import cone
from opt1 import basis,gr,M
def val(y,B,x,kap,Lm=1e9,full=False):
    h=y@B;_,K2,*_=cone(x,h*1e-3);K2*=1e6
    if not K2>1e-12: return -99.
    h=h*np.sqrt(kap/K2);kV,K2,dK,E2,dE,E,L=cone(x,h)
    if full: return -dK/kV,kV,K2,E,L
    if not np.isfinite(dK/kV) or L>Lm: return -99.
    return -dK/kV
def job(a):
    kind,seed,it,N,kap,Lm=a;x=gr(kind,N);B=basis(kind,M,x);rng=np.random.default_rng(seed);y=rng.standard_normal(M);f=val(y,B,x,kap,Lm);s=.5
    for _ in range(it):
        z=y+s*np.linalg.norm(y)/3*rng.standard_normal(M)*(rng.random(M)<.4);g=val(z,B,x,kap,Lm)
        if g>f: y,f=z,g;s*=1.4
        else: s*=.95
        s=max(s,1e-3)
    x2=gr(kind,4*N-3);return kind,seed,f,val(y,basis(kind,M,x2),x2,kap,Lm,True),y
if __name__=='__main__':
    it=int(sys.argv[1]);Lm=float(sys.argv[2])
    with get_context('fork').Pool(6) as P:
        for kap in map(float,sys.argv[3:]):
            R=P.map(job,[(k,s,it,161,kap,Lm) for k in ('cos','poly','step','log1','log0') for s in range(4)],chunksize=1);print('kappa',kap,'1-kappa',round(1-kap,4),end=' | ')
            for k in ('cos','poly','step','log1','log0'):
                b=max((r for r in R if r[0]==k),key=lambda r:r[2]);print('%s %.4f (%.4f; E %.2g L %.2g)'%(k,b[2],b[3][0],b[3][3],b[3][4]),end='  ')
            print(flush=True)
