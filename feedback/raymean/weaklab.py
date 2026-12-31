"""Weak-field minimum at interior labels (y,1): [kap/2-(e^K-1)-T]/K^2 -> [W4(y,1)-T4(y,1)]/K2(y,1)^2. Amplitude chosen so that K at (y0,1) is 1e-3. Data free in 12 functions, label y free."""
import sys,json,zlib;from lab import *;import adv
@nb.njit(**O)
def last(v,h0):
    """K,kap/2,T at labels (v_i, last ray)"""
    N=len(v);h=h0.copy();hd=h0.copy();K=np.zeros(N);Kd=np.zeros(N);T=0.;A=np.zeros((5,N));B=np.zeros((5,N));o=np.zeros(1);R=np.zeros((3,N));L=N-1
    for i in range(N-1):
        d=v[i+1]-v[i];rhs(v,h,K,hd,Kd,i,N,A,o);rhs(v,h+d*A[1],K+d*A[0],hd+d*A[3],Kd+d*A[2],i+1,N,B,o)
        for j in range(i+1,N):
            K[j]+=d*(A[0,j]+B[0,j])/2;h[j]+=d*(A[1,j]+B[1,j])/2;Kd[j]+=d*(A[2,j]+B[2,j])/2;hd[j]+=d*(A[3,j]+B[3,j])/2
        T+=d*(A[4,L]+B[4,L])/2;R[0,i+1]=K[L];R[1,i+1]=Kd[L]/2;R[2,i+1]=T
    return R
def B(b,v):
    g=lambda c,w:np.exp(-((v-c)/w)**2)
    if b=='near':  return np.array([np.exp(-((np.log(1-v+3e-3)+a)/.5)**2) for a in np.linspace(0,5.5,12)]).T
    if b=='cos': return np.array([np.cos(np.pi*k*v) for k in range(1,13)]).T
    if b=='bump': return np.array([g(c,.06) for c in np.linspace(0,1,12)]).T
    if b=='log0': return np.array([np.exp(-((np.log(v+3e-3)+a)/.5)**2) for a in np.linspace(0,5.5,12)]).T
def gr(N,b): return 1-geo(N,3e-4) if b=='near' else np.linspace(0,1,N)
def geo(N,e): t=np.linspace(0,1,N);a=np.arcsinh(1/e);x=.4*t+.6*e*np.sinh(a*t);return (x/x[-1])[::-1]
def grd(N,b):
    if b=='near': x=1-geo(N,3e-3)
    elif b=='log0': x=geo(N,3e-3)[::-1].copy()
    else: x=np.linspace(0,1,N)
    x=np.sort(x);x[0]=0;x[-1]=1;return x
def val(c,b,N,Bm=None,v=None):
    v=grd(N,b) if v is None else v;h=(B(b,v) if Bm is None else Bm)@c;h=h-h[0];h/=np.ptp(h)
    r=last(v,.02*h);h*=.02*np.sqrt(1e-3/max(r[0].max(),1e-30));r=last(v,h);K,k,T=r;q=np.arange(N)>N//12;m=np.where(q&(K>1e-6),(k-np.expm1(K)-T)/np.where(K>0,K,1)**2,9.);j=int(m.argmin());return float(m[j]),v[j],K[j],T[j]
def task(a):
    b,st=a;rng=np.random.default_rng(zlib.crc32(repr(a).encode()));N=121;v=grd(N,b);Bm=B(b,v);f,c=adv.cma(lambda q:val(q,b,N,Bm,v)[0],12,rng,150);return dict(b=b,st=st,f=float(f),c=list(map(float,c)),fine=[[float(t) for t in val(c,b,M)] for M in (241,481,961)])
if __name__=='__main__':
    import multiprocessing as mp
    with mp.get_context('fork').Pool(4) as p:
        for d in p.imap_unordered(task,[(b,s) for s in range(2) for b in ('near','cos','bump','log0')]): open('weaklab.jsonl','a').write(json.dumps(d)+'\n');print(d['b'],d['st'],'%.4f'%d['f'],np.round(d['fine'],5).tolist(),flush=True)
