"""Search for a failure of monotonicity/convexity in amplitude, large data (e=0.8, up to 18% of the mass radiated in)."""
import numpy as np, json
from nl import *
e=.8; rp,rm,kp,km=rn(e); rng=np.random.default_rng(7); res=[]; T=(4.,7.,11.)
def one(f,h,S):
    Q=[]
    for s in S:
        try: a=run(lambda v:s*f(v),e=e,v1=11.,h=h,wout=[0.,2.,5.])
        except Exception: break
        if a['n']<len(a['v']) or not a['vpH'][0]>.82: break
        o=a['out'][:,[int(round(t/h)) for t in T],:]; Q.append(np.stack([o[...,7],o[...,1]-a['vpH'][[int(round(t/h)) for t in T]],o[...,1],-np.log(o[...,2]),-o[...,0]]))
    return np.array(Q)
nm=['x','vpi-vpi_H','vpi','-log kap','-r']
blue=np.zeros((3,3),bool)
for i,w in enumerate((0,2,5)):
    for j,t in enumerate(T): blue[i,j]=t>w+.5
for k in range(16):
    q=rng.uniform(0,2.5); c=rng.normal(size=4); om=rng.uniform(.3,5,4); ph=rng.uniform(0,6.28,4)
    g=lambda v:ramp(v,.3,2)*(1+v)**-q*sum(ci*np.cos(o*v+p) for ci,o,p in zip(c,om,ph))
    v=np.arange(0,11,.01); n=np.sqrt(.17/(.5*np.sum(g(v)**2)*.01)); f=lambda v:n*g(v)
    r={}
    for h in (.02,.01):
        Q=one(f,h,np.linspace(.1,1,10))
        if len(Q)<4: r[h]='short %d'%len(Q); continue
        d1=np.diff(Q,axis=0)[:,:,blue]; d2=np.diff(Q,2,axis=0)[:,:,blue]; sc=abs(Q).max(0)[:,blue]+1e-300
        r[h]={m:('%.1e'%(d1[:,i]/sc[i]).min(),'%.1e'%(d2[:,i]/sc[i]).min()) for i,m in enumerate(nm)}
    res.append(dict(k=k,q=q,r={str(a):b for a,b in r.items()})); print(k,'%.2f'%q,r[.01],flush=True); json.dump(res,open('amp.json','w'))
