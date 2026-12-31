"""K4 check by three amplitudes; minimization of K4/K2^2 with more modes, uniform and log-in-(x-v) modes."""
from quartic import *
from multiprocessing import get_context
def go(z):
    kind,m,sd,n=z;os.environ['OMP_NUM_THREADS']='1';g=np.random.default_rng(sd)
    def B(n):
        x=np.linspace(0,1,n)
        if kind=='cos': return np.array([np.cos(np.pi*k*x) for k in range(1,m+1)])/np.arange(1,m+1)[:,None]**.5,x[1]
        y=np.log(1-x+.02)/np.log(.02);return np.array([np.cos(np.pi*k*y) for k in range(1,m+1)])/np.arange(1,m+1)[:,None]**.5,x[1]
    s=minimize(obj2,g.normal(size=m),args=B(n),method='BFGS',options=dict(maxiter=250))
    return kind,m,sd,n,round(s.fun,4),[round(obj2(s.x,*B(k)),4) for k in (2*n-1,4*n-3)],np.round(s.x/np.abs(s.x).max(),3).tolist()
def obj2(a,B,d): z=K24(a@B,d);return z[1]/z[0]**2
if __name__=='__main__':
    N=8000;r=grid(4.,N);j=N//2-1;S=np.array([.02,.03,.045,.06])
    k=[q(r,s*gauss(r,1.,.5))[6][j]/s**2 for s in S];print('evolution fit: K2,K4,K6 =',np.linalg.lstsq(np.vander(S**2,4,increasing=True),np.array(k),rcond=None)[0][:3],flush=True)
    with get_context('fork').Pool(8) as p:
        for x in p.imap_unordered(go,[(k,m,sd,161) for m in (14,24) for sd in range(3) for k in ('cos','log')]): print(x,flush=True)
