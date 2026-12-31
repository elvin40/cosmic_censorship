import numpy as np, json, sys
from nl import *
e=.95; rp,rm,kp,km=rn(e); res={}
h=.01
def rep(name,f,v1=30.,w1=0.,**k):
    a=run(f,e=e,v1=v1,w1=w1,h=h,**k); o=a['out'][0]; J=[int(t/h) for t in (10,15,20,25,v1)]
    res[name]=dict(n=a['n'],logx=[float(np.log(o[j,7])) for j in J],vpi=[float(o[j,1]) for j in J],kap=[float(o[j,2]) for j in J],r=float(o[-1,0]),al=[float(o[j,5]) for j in J],be=[float(o[j,6]) for j in J],f=[float(a['f'][j]) for j in J],
      gmax=float(np.max(abs(a['prof'][1][(a['w']<15)&(a['w']>8)]))))
    print(name,json.dumps(res[name]),flush=True); json.dump(res,open('exps.json','w')); return a
print('--- E2: regular iff f decays faster than e^{-km v}; km=',km)
for q in (.5,.8,1.2,1.6): rep(f'exp{q}',lambda v:.2*ramp(v)*np.exp(-q*km*v),v1=40.)
print('--- E1/E3: tail and oscillating data, same envelope')
env=lambda v:.1*ramp(v,1,6)*(1+v)**-2.
rep('tail',env)
for om in (.5,1.,2.): rep(f'cos{om}',lambda v:env(v)*np.cos(om*v))
rep('chirp',lambda v:env(v)*np.cos(v*v/4))
print('--- E4: amplitude')
for s in (.25,.5,1.,1.5,2.,3.,4.,6.): rep(f'amp{s}',lambda v:s*env(v))
