# minimize rate/(kV) over h for G=c*K2+mu*E2/2, under G<=Gmax
import numpy as np,sys,time
from multiprocessing import get_context
from onecone import rate
def basis(kind,m,x):
    if kind=='cos': return np.array([np.cos(np.pi*k*x) for k in range(1,m+1)])
    if kind=='poly': return np.array([x**k for k in range(1,m+1)])
    if kind=='step': return np.array([np.tanh((x-c)/.04) for c in np.linspace(.03,.97,m)])
    if kind=='log1': return np.array([np.cos(k*np.pi*np.log(1-x+1e-4)/np.log(1e-4)) for k in range(1,m+1)])
    if kind=='log0': return np.array([np.cos(k*np.pi*np.log(x+1e-4)/np.log(1e-4)) for k in range(1,m+1)])
def gr(kind,N):
    s=np.linspace(0,1,N);return 1-(1-s)**4 if kind=='log1' else s**4 if kind=='log0' else (1-np.cos(np.pi*s))/2
M=10
def val(y,B,x,c,mu,Gm):
    h=y@B;I,kV,G,K2,E,L=rate(x,h,c,mu)
    if not np.isfinite(I) or kV<1e-14: return 9.
    if G>Gm:  # rescale to G=Gm
        lo,hi=0.,1.
        for _ in range(40):
            m=(lo+hi)/2
            if rate(x,m*h,c,mu)[2]>Gm: hi=m
            else: lo=m
        I,kV,G,K2,E,L=rate(x,lo*h,c,mu)
    return I/kV
def job(a):
    kind,seed,it,N,c,mu,Gm=a;x=gr(kind,N);B=basis(kind,M,x);rng=np.random.default_rng(seed);y=rng.standard_normal(M)*rng.choice([.1,.5,2.]);f=val(y,B,x,c,mu,Gm);s=.5
    for _ in range(it):
        z=y+s*np.linalg.norm(y)/3*rng.standard_normal(M)*(rng.random(M)<.4)
        if rng.random()<.2: z=y*np.exp(rng.standard_normal()*s)
        g=val(z,B,x,c,mu,Gm)
        if g<f: y,f=z,g;s*=1.4
        else: s*=.95
        s=max(s,1e-3)
    x2=gr(kind,4*N-3);B2=basis(kind,M,x2);f2=val(y,B2,x2,c,mu,Gm);r=rate(x2,y@B2,c,mu);return kind,seed,f,f2,r,y
if __name__=='__main__':
    c,mu,Gm=map(float,sys.argv[1:4]);t=time.time();it=int(sys.argv[4]) if len(sys.argv)>4 else 1500
    with get_context('fork').Pool(6) as P:
        R=P.map(job,[(k,s,it,161,c,mu,Gm) for k in ('cos','poly','step','log1','log0') for s in range(5)],chunksize=1)
    R.sort(key=lambda r:r[3]);print('c %.2f mu %.2f Gmax %.2f  time %.0f'%(c,mu,Gm,time.time()-t))
    for r in R[:4]: print(r[0],r[1],'min rate/kV %.5f refined %.5f'%r[2:4],'kV %.3g G %.3g K2 %.3g E %.3g L %.3g'%r[4][1:])
