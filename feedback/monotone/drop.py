"""largest relative drop of S3 (and of R3-1/2, R4-1/6) along an ingoing ray: min over v and y1<y2 of q(y2,v)/q(y1,v). core pulses of free sign. Search on 201 rays, then 401, 801, 1601 rays"""
import sys;sys.argv=[sys.argv[0]]+sys.argv[1:];T_=float(sys.argv[2]);sd=int(sys.argv[1]);Q=int(sys.argv[3])
from reftest import *
from scipy.optimize import minimize
import time
def data(p,N):                                 # three tanh pulses in phi at c_i, one grid: log spacing down to the smallest scale
    c=[10**-min(abs(p[0]),3),.3*10**-min(abs(p[1]),2),min(.9,10**-min(abs(p[2]),1))];eps=min(c)/3
    v=np.linspace(0,1,N);L=np.arcsinh(1/eps);v=eps*np.sinh(L*v);v[0]=0;v[-1]=1;vp=np.hypot(v,eps)*L/(N-1);h=0
    for a,q,w in zip(p[3:6],c,p[6:9]):
        s=q*np.clip(abs(w),.25,1.);h=h+a*th(v,1.,1.,q,s)[3]
    return v,vp,h
def m(p,N,Q=Q):
    v,vp,h=data(p,N);cut=N//20;c1,c2,c3,c4=series(v,vp,h/np.max(abs(h)));S=c3-c2**2/(2*c1);j=np.arange(N)[None];i=np.arange(0,N,2)[:,None]
    with np.errstate(all='ignore'): q=[S,c1*c3/c2**2-.5,c1**2*c4/c2**3-1/6][Q]
    ok=(j>=i+cut)&(i>=8)&np.isfinite(q)&(S>1e-5*c3);z=np.where(ok,q,-np.inf);pk=np.maximum.accumulate(z,axis=0);r=np.where(ok,q/np.where(pk>0,pk,1),9);k=np.unravel_index(r.argmin(),r.shape)
    k1=z[:k[0]+1,k[1]].argmax();return r[k],v[2*k1],v[2*k[0]],v[k[1]],np.where(ok,S/c3,9).min()
if __name__=='__main__':
    rng=np.random.default_rng(sd);t0=time.time();res=[]
    def safe(p):
        try: return m(p,201)[0]
        except Exception: return 9.
    while time.time()-t0<T_:
        p=np.concatenate([rng.uniform(0,3,1),rng.uniform(0,2,1),rng.uniform(0,1,1),rng.normal(size=3),rng.uniform(.3,1,3)]);r=minimize(safe,p,method='Nelder-Mead',options=dict(maxfev=500));res.append((r.fun,r.x))
    for f,p in sorted(res,key=lambda q:q[0])[:3]:
        print(['S3','R3-1/2','R4-1/6'][Q],'%.4f'%f,np.round(p,4).tolist(),*['\n   N=%d ratio %.4f y1=%.4g y2=%.4g v=%.4g, min S/c3 %.3g'%(N,*m(p,N)) for N in (401,801,1601)],flush=True)
