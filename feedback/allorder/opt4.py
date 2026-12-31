# conjecture (I): I(h)=kV(1-G)+DG[X] >= 0 for G=K2+(mu/2)E2 on {G<=1}. More functions, field strength fixed (L>=L0) to test strong fields. Minimizes I/(kV*G).
import numpy as np,sys,time
from multiprocessing import get_context
import opt1;from opt1 import basis,gr
from onecone import rate
def val(y,B,x,mu,L0,full=False):
    h=y@B;I,kV,G,K2,E,L=rate(x,h,1.,mu);q=1.
    if not np.isfinite(L) or L<1e-12: return 99.
    if G>1:
        lo,hi=0.,1.
        for _ in range(45):
            m=(lo+hi)/2
            if rate(x,m*h,1.,mu)[2]>1: hi=m
            else: lo=m
        q=lo;I,kV,G,K2,E,L=rate(x,q*h,1.,mu)
    if full: return I/(kV*G),kV,G,K2,E,L
    if L<L0 or L>300 or not np.isfinite(I): return 99.
    return I/(kV*G)
def job(a):
    kind,seed,it,N,mu,L0,M=a;x=gr(kind,N);B=basis(kind,M,x);rng=np.random.default_rng(seed)
    for _ in range(400):
        y=rng.standard_normal(M)*np.exp(rng.uniform(-3,2.5));f=val(y,B,x,mu,L0)
        if f<99: break
    s=.5
    for _ in range(it):
        z=y+s*np.linalg.norm(y)/3*rng.standard_normal(M)*(rng.random(M)<.4)
        if rng.random()<.2: z=y*np.exp(rng.standard_normal()*s)
        g=val(z,B,x,mu,L0)
        if g<f: y,f=z,g;s*=1.4
        else: s*=.95
        s=max(s,1e-3)
    x2=gr(kind,4*N-3);return kind,f,val(y,basis(kind,M,x2),x2,mu,L0,True)
if __name__=='__main__':
    it=int(sys.argv[1]);M=int(sys.argv[2])
    with get_context('fork').Pool(6) as P:
        for mu in map(float,sys.argv[3:]):
            for L0 in (0,.1,1,5,30):
                R=P.map(job,[(k,s,it,161,mu,L0,M) for k in ('cos','poly','step','log1','log0') for s in range(6)],chunksize=1);R=[r for r in R if r[1]<99];b=min(R,key=lambda r:r[2][0])
                print('mu',mu,'L>=',L0,'runs',len(R),'min I/(kG) %.4f refined %.4f'%(b[1],b[2][0]),b[0],'G %.3g K2 %.3g E %.3g L %.3g'%b[2][2:],flush=True)
