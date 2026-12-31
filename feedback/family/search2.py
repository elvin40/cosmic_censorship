"""Better optimiser for the trapping criterion: soft maximum + BFGS with numerical gradient, start in the gauge of B, continuation in c."""
import numpy as np, json, sys, os, time
from scipy.optimize import minimize
import trap, trap_scan
from trap import *
from trap_scan import cstar, values_n
def gauge(e,c): return np.array([0,(e+c)/3,0,(e-c),0])
def soft(p,ep,cc,g,both,T):
    v=values_n(p,ep,cc,g); u=np.concatenate([np.r_[a,b] if both else a for a,b in v]); m=u.max(); return m+np.log(np.mean(np.exp((u-m)*T)))/T
def fit(p,ep,cc,both,g=None,Ts=(8,25,80,250)):
    g=g or grids(25,24,18); n=len(p)
    for T in Ts:
        f=lambda p:soft(p,ep,cc,g,both,T); 
        def fg(p): d=1e-5; I=np.eye(n)*d; return f(p),np.array([(f(p+i)-f(p-i))/2/d for i in I])
        p=minimize(fg,p,jac=True,method='BFGS',options=dict(maxiter=60)).x
    return cost(p,ep,cc,g,both),p
if __name__=='__main__':
    both=sys.argv[1]=='both'; fn=f'search2_{sys.argv[1]}.json'; res=json.load(open(fn)) if os.path.exists(fn) else {}
    for ep in [float(v) for v in sys.argv[2:]]:
        ref=None
        for f in ([0,.05,.2,.4,.5/cstar(2) if ep==2 else .55,.7,.8,.9,.95,.98] if ep>=.5 else [.05,.3,.6,.85,.95]):
            cc=f*cstar(ep); key=f'{ep},{f:.3f}'
            if key in res:
                if res[key]['fine']<0: ref=np.array(res[key]['p'])-np.r_[0,0,0,gauge(ep,cc),0,0,0]
                continue
            starts=[ref] if ref is not None else []
            if ref is None or f in (.7,.9): starts+=[np.r_[ka,0,0,-a,0,-2*a,0,-a,b,0,b] for ka in (-3.,-1.) for a in (.1,.3) for b in (0.1,ep/3)]
            best=None
            for s in starts:
                r=fit(s+np.r_[0,0,0,gauge(ep,cc),0,0,0],ep,cc,both); 
                if best is None or r[0]<best[0]: best=r
                if best[0]<-.1: break
            fine=cost(best[1],ep,cc,grids(161,180,100),both); 
            if fine<0: ref=best[1]-np.r_[0,0,0,gauge(ep,cc),0,0,0]
            res[key]=dict(eps=ep,c=cc,k=cones(ep,cc)[0],fine=fine,p=best[1].tolist()); json.dump(res,open(fn,'w'),indent=1); print(sys.argv[1],ep,f'{f:.3f}','c',round(cc,4),'k',round(cones(ep,cc)[0],3),'coarse',round(best[0],4),'fine',round(fine,4),flush=True)
