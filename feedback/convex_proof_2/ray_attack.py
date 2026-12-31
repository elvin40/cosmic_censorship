"""Local search for the smallest R/(2 int theta^2) (r-chart or label chart), and for smallest (that-1)/K. 14 coefficients, bases: cosines, log-scaled bumps at the center, log-scaled bumps at the last ray. Final data re-evaluated at finer grids."""
from ray_sign import *
def base(b,x):
    if b=='cos': return np.array([np.cos(np.pi*k*x) for k in range(1,15)])
    z=np.linspace(np.log(.03),0,14);y=x if b=='logc' else 1-x;return np.array([np.exp(-((np.log(y+1e-3)-c)/.35)**2) for c in z])
def val(c,b,f,N,ch,ob):
    x=np.linspace(0,1,N);h=c@base(b,x);h=h*EL.thr(x,h,1e-8)*f;z=R(x,h);return (z[ch] if ob==0 else (z[ch]-1)/z[3]),z[ch],z[3]
from multiprocessing import get_context
def go(a):
    b,f,ch,ob,sd,n=a;nb.set_num_threads(2);g=np.random.default_rng(sd);c=g.normal(size=14)*np.exp(-np.arange(14)/g.uniform(3,15));y=val(c,b,f,101,ch,ob)[0];y0=y;s=.3
    for i in range(n):
        d=c+s*abs(c).max()*g.normal(size=14)*(g.random(14)<.4);z=val(d,b,f,101,ch,ob)[0]
        if z<y:y,c=z,d;s*=1.2
        else:s=max(s*.95,.01)
    return a,y0,y,[val(c,b,f,N,ch,ob) for N in (201,401)]
if __name__=='__main__':
    n=int(sys.argv[1])
    with get_context('spawn').Pool(4) as P:
        for a,y0,y,o in P.imap(go,[(b,f,ch,ob,sd,n) for ob in (0,1) for ch in (0,1) for b in ('cos','logc','logV') for f,sd in ((.4,0),(.9,1),(.98,2))]): print(*a,'start %.3f end %.3f | refined'%(y0,y),' '.join('(%.4f, R/n %.4f, K %.3g)'%q for q in o),flush=True)
