import numpy as np, json
from nl import *
res={}
e=.995; rp,rm,kp,km=rn(e); print('kp,km,2kp/km',kp,km,2*kp/km)
for q in (.6,.8,1.,1.2):
    for h in (.04,.02):
        a=run(lambda v:.05*ramp(v)*np.exp(-q*km*v),e=e,v1=90.,h=h); o=a['out'][0]; J=[int(t/h) for t in (30,50,70,90)]
        res[f'reg{q}_{h}']=[[float(o[j,7]) for j in J],[float(o[j,1]) for j in J]]; print(q,h,'x',['%.4g'%o[j,7] for j in J],'vpi',['%.6g'%o[j,1] for j in J],'slope',round(np.log(o[J[3],7]/o[J[2],7])/20/km,3),'linear prediction 2(1-q)=',2-2*q,flush=True)
        json.dump(res,open('exps2.json','w'))
# amplitude: second differences of log x, vpi, -log kap at fixed (w,v)
e=.95; rng=np.random.default_rng(1); h=.02; bad={}
def fam(k):
    if k==0: return lambda v:.1*ramp(v,1,6)*(1+v)**-2.
    c=rng.normal(size=5); om=rng.uniform(.2,2,5); ph=rng.uniform(0,6.28,5); q=rng.uniform(1.2,3)
    return lambda v:.15*ramp(v,1,5)*(1+v)**-q*sum(ci*np.cos(o*v+p) for ci,o,p in zip(c,om,ph))
for k in range(14):
    f=fam(k); S=np.linspace(.25,4,16); Q=[]
    for s in S:
        try: a=run(lambda v:s*f(v),e=e,v1=20.,h=h,wout=[0.,5.,10.])
        except Exception as x: break
        if a['n']<len(a['v']) or a['vpH'][0]<.955: break
        o=a['out'][:,[int(12/h),int(20/h)],:]
        Q.append(np.stack([np.log(o[...,7]),o[...,1]-a['vpH'][[int(12/h),int(20/h)]],o[...,1],-np.log(o[...,2]),o[...,7]]))
    Q=np.array(Q)
    if len(Q)<4: print(k,'too few',len(Q)); continue
    d1=np.diff(Q,axis=0); d2=np.diff(Q,2,axis=0); names=['log x','vpi-vpi_H','vpi','-log kap','x']
    r={n:(float(d1[:,i].min()),float(d2[:,i].min()/max(1e-300,abs(Q[:,i]).max()))) for i,n in enumerate(names)}
    res[f'amp{k}']=r; print(k,len(Q),{n:('%.1e'%a,'%.1e'%b) for n,(a,b) in r.items()},flush=True); json.dump(res,open('exps2.json','w'))
