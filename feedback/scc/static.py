"""Field along the Cauchy horizon, b(w)=r phi_w at v=v1, for equal envelopes and different frequency content."""
import numpy as np, json
from nl import *
e=.95; rp,rm,kp,km=rn(e); env=lambda v:.1*ramp(v,1,12)*(1+v)**-2.; out={}
R0=np.sinh(np.log(rp/rm))
for name,f in [('tail',env),('cos(km v)',lambda v:env(v)*np.cos(km*v)),('cos(3km v)',lambda v:env(v)*np.cos(3*km*v)),('cos(v^2/8)',lambda v:env(v)*np.cos(v*v/8))]:
    for h in (.02,.01):
        a=run(f,e=e,v1=40.,h=h,w1=10.); w=a['w']; b=abs(a['prof'][1]); x=a['prof'][3]; W=[14,18,22,26]
        E=[float(b[(w>q-1.5)&(w<q+1.5)].max()/env(np.array([q]))[0]) for q in W]
        out[f'{name},{h}']=E; print(name,h,'max|b|/envelope near w=14,18,22,26',['%.2e'%t for t in E],'x(w1) %.3g vpi(w1) %.5g'%(a['out'][0,-1,7],a['out'][0,-1,1]),flush=True)
        json.dump(out,open('static.json','w'))
print('R(0)',R0)
