"""Theorem 2: sign of theta_s while the march in s is resolved (Fourier tail below 1e-6), random periodic cone data, two resolutions."""
import sys; sys.path.insert(0,'.')
from phase import *
import warnings; warnings.filterwarnings('ignore')
def data(seed,n):
    r=np.random.default_rng(seed); P=r.choice([.5,1,2,4])*P0; t=grid(n,P); A=10**r.uniform(-2.,-.4); u=sum(r.normal()*np.cos(2*np.pi*m*t/P+r.uniform(0,7))/m for m in (1,2)); u/=np.sqrt((u**2).mean()); k=min(r.uniform(.9,1.6)*A*A,.65)*(1 if r.random()<.6 else 0)+r.uniform(0,.65)*(0 if r.random()<.6 else 1); return Cone(-k+A*u,P)
def job(q):
    s,n=q; c=data(s,n)
    if not(c.th.min()>=1 and c.B0.min()>=0 and c.ab<.5): return None
    d=ext(c,s0=1e-4,smax=20,rtol=1e-9,atol=1e-11)[3]; Y=d['Y']; dth=np.diff(Y[3],axis=1).min(0); th=Y[3].max(0)[1:]; tail=np.abs(np.fft.fft(Y[3],axis=0))[n//4:n//3+1].max(0)[1:]/n
    good=np.cumsum(tail>1e-6)==0
    if good.sum()<10: return None
    return s,n,dth[good].min(),th[good].max(),np.exp(Y[0].max(0)[1:][good].max()),Y[3].min()
if __name__=='__main__':
    with Pool(8) as p:
        for n in (48,96):
            R=[r for r in p.map(job,[(s,n) for s in range(600)]) if r]; w=min(R,key=lambda r:r[2]); print(n,len(R),'worst increment while resolved',w,'min theta',min(r[5] for r in R),'median kappa reached',np.median([r[4] for r in R]))
