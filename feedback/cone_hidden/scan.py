"""Search for an outer trapped sphere in the exterior over cones starting from sections e^{2f}, f=c1 y^2+c2 y^4+c3 y^6."""
import numpy as np, json, sys
from ext import run
from scipy.optimize import minimize
def score(lam,c,n,r1=1e3):
    if max(abs(np.array(c)))>6: return 9.,None
    try: o=run(lam,c=c,n=n,r1=r1,rtol=1e-7)
    except Exception: return 5.,None
    TH=o['TH']; r=o['r'][:,None]
    ok=np.abs(TH).max(1)<1e4
    if not ok.any(): return 5.,o
    # scale-free: min over cuts r=const of max_y theta, in units of 1+r/2
    s=(TH*(1+r/2))[ok].max(1).min()
    return (s if s>0 else TH[ok].max(1).min()),o
if __name__=='__main__':
    out=open('scan.jsonl','a'); rng=np.random.default_rng(1)
    seeds=[(-.4,0,0),(-.8,0,0),(0,-.3,0),(0,0,-.3),(-1.2,.3,0),(.5,-.6,0)]
    for lam in map(float,sys.argv[1].split(',')):
        best=(9,None)
        for s0 in seeds:
            if best[0]<0: break
            R=minimize(lambda c:score(lam,c,18)[0],s0,method='Nelder-Mead',options=dict(maxfev=60,xatol=1e-3,fatol=1e-4,initial_simplex=np.array([s0]+[np.array(s0)+d for d in .2*np.eye(3)])),callback=None)
            if R.fun<best[0]: best=(float(R.fun),list(map(float,R.x)))
        chk=[]
        for n in(24,32):
            s,o=score(lam,best[1],n); chk.append((n,float(s),o and o['kind'],o and o['rend'],o and o['res']))
        rec=dict(lam=lam,best=best,check=chk); print(json.dumps(rec),flush=True); out.write(json.dumps(rec)+'\n'); out.flush()
