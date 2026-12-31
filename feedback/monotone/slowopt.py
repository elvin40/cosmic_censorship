"""search in the slow-core + pulses class: smallest x S3'/S3 (x=v-y) over all labels; result re-evaluated on finer grids"""
from reftest import *
from scipy.optimize import minimize
def data(p,N):
    x,B,le,lA,lc,ls,B2,lc2=p;eps=10**-(1+min(abs(le),6));A=10**-min(abs(lA),4);c=min(10**-abs(lc),.9);s=c*10**-(.3+abs(ls));c2=min(10**-abs(lc2),.95)
    v,vp=grid(N,eps,c,s);t=th(v,eps,A,c,s);t2=th(v,eps,A,c2,.3*c2);return v,vp,x*t[2]+B*t[3]+B2*t2[3]
def m(p,N,cut):
    v,vp,h=data(p,N);c1,c2,c3,_=series(v,vp,h/np.max(abs(h)));S=c3-c2**2/(2*c1);j=np.arange(N)[None];i=np.arange(0,N,2)[:,None];X=v[j]-v[i]
    with np.errstate(all='ignore'):
        L=np.log(np.where(S>0,S,np.nan));d=(L[2:]-L[:-2])/((v[i][2:]-v[i][:-2])/X[1:-1]);rel=S/c3
    ok=((j>=i+cut)&(v[i]>1e-5))[1:-1]&np.isfinite(d)&(rel[1:-1]>1e-5)&(j<N-3);z=np.where(ok,d,9.);k=np.unravel_index(z.argmin(),z.shape);return z[k],v[2*(k[0]+1)],v[k[1]],rel[k[0]+1,k[1]],np.nanmin(np.where(ok,rel[1:-1],9))
rng=np.random.default_rng(int(sys.argv[1]));import time;t0=time.time();T=float(sys.argv[2]);res=[]
def safe(p):
    try: return m(p,201,10)[0]
    except Exception: return 9.
while time.time()-t0<T:
    p=np.array([1,rng.normal()*3,rng.uniform(2,9),rng.uniform(0,3),rng.uniform(0,2),rng.uniform(0,1),rng.normal()*3,rng.uniform(0,1)])
    r=minimize(safe,p,method='Nelder-Mead',options=dict(maxfev=400));res.append((r.fun,r.x))
for f,p in sorted(res,key=lambda q:q[0])[:4]:
    print('%.4f'%f,np.round(p,3),*['N=%d: %.4f @(%.3g,%.3g) S/c3=%.2e min %.2e'%(N,*m(p,N,q)) for N,q in ((401,20),(801,40),(1601,80))],flush=True)
