import json,sys,numpy as np
from scan import score
from scipy.optimize import minimize
import warnings; warnings.filterwarnings('ignore')
out=open('refine.jsonl','a')
for lam,s0 in ((8,(-.2222,.0111,-.1667)),(-8,(-.538,-.143,.162)),(5,(-.36,-.02,.07)),(-5,(-.33,.1375,-.0125)),(4,(-.36,-.02,.07)),(3,(-.35,-.05,.08)),(-3,(-.33,.13,0))):
    best=(9,None)
    for s in (s0,(-.45,0,0)):
        R=minimize(lambda c:score(lam,c,32,20.)[0],s,method='Nelder-Mead',options=dict(maxfev=45,initial_simplex=np.array([s]+[np.array(s)+d for d in .06*np.eye(3)])))
        if R.fun<best[0]: best=(float(R.fun),list(map(float,R.x)))
        if best[0]<1e-9: break
    chk=[]
    for n in(24,32,40,48):
        s,o=score(lam,best[1],n,20.); chk.append((n,round(float(s),4),o and o['kind'],o and round(o['rend'],4),o and round(o['res'],6)))
    rec=dict(lam=lam,best=best,check=chk); print(json.dumps(rec),flush=True); out.write(json.dumps(rec)+'\n'); out.flush()
