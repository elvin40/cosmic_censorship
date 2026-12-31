"""Refinement of R=K''/(K')^2 (sigma=s^2) and of the smallest eigenvalue of Hess K on data with steep fronts: |1-r^2|^p, log profile, smoothed step h=tanh((r-1)/w). Grids clustered at r=1 with core eps. Exact derivatives (jet.py): with K(h+t h), s=1+t: sigma-derivatives from K1,K2."""
from jet import *
def job(a):
    nm,fn,N,eps=a;v=dn.grid(1.6,N,1.,eps,.6);h=fn(v);s0=EL.thr(v,h,1e-12);best=(99,);bk=(99,)
    for x in 1-10**-np.arange(.2,5.01,.3):
        q=run(v,h*s0*x,h*s0*x);k0,k1,k2=q[:,len(v)//20:-1];Ks=k1/2;Kss=(2*k2-k1)/4              # sigma=(1+t)^2 at base 1: K_sigma=K_t/2, K_ss=(K_tt-K_t)/4
        with np.errstate(all='ignore'): R=np.where(k0>1e-3,Kss/Ks**2,99);Z=np.where(k0>1e-3,Kss/k0,99)
        i=int(np.nanargmin(R));best=min(best,(float(R[i]),float(1-x),float(v[len(v)//20+i]),float(k0[i])));bk=min(bk,(float(np.nanmin(Z)),))
    return '%s N %d eps %g: min R %.4f at 1-s/s* %.2g V %.5f K %.3g | min sigma^2K_ss/K %.4g'%(nm,N,eps,*best,bk[0])
F={'pow0.15':lambda r:np.abs(1-r*r)**.15,'pow0.05':lambda r:np.abs(1-r*r)**.05,'pow0.4':lambda r:np.abs(1-r*r)**.4,'step.01':lambda r:np.tanh((r-1)/.01),'step.001':lambda r:np.tanh((r-1)/.001),'log1e-3':lambda r:-.5*np.log((1-r*r)**2+1e-6)}
if __name__=='__main__':
    Q=[(k,F[k],N,e) for k in F for e in (1e-3,1e-5) for N in (500,1000,2000)]
    import os
    kids=[]
    for w in range(4):
        pid=os.fork()
        if pid==0:
            for q in Q[w::4]: print(job(q),flush=True)
            os._exit(0)
        kids.append(pid)
    for p in kids: os.waitpid(p,0)
