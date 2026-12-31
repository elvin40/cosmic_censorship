"""Failure of monotonicity in amplitude: rays labeled by r on the initial cone v=0 (geometric label), three resolutions; then simple data."""
import numpy as np, json
from nl import *
from nl import march
e=.8; rp,rm,kp,km=rn(e); out={}
rng=np.random.default_rng(7); q=rng.uniform(0,2.5); c=rng.normal(size=4); om=rng.uniform(.3,5,4); ph=rng.uniform(0,6.28,4)
g0=lambda v:ramp(v,.3,2)*(1+v)**-q*sum(ci*np.cos(o*v+p) for ci,o,p in zip(c,om,ph))
g1=lambda v:ramp(v,.3,2)*np.exp(-v/2)*np.sin(2*v)
g2=lambda v:ramp(v,.3,2)*(1+v)**-2.
for name,g in (('rand',g0),('sin',g1),('tail',g2)):
    v=np.arange(0,11,.01); n=np.sqrt(.17/(.5*np.sum(g(v)**2)*.01))
    for h in (.02,.01,.005):
        rows=[]
        for s in np.linspace(.1,1,10):
            a=run(lambda v:s*n*g(v),e=e,v1=9.,h=h,w1=-1.)
            w=a['w']; r0=None
            # initial radius of each ray: RN profile + shift, recomputed as in run()
            from scipy.integrate import solve_ivp
            lam0=lambda t,r:-(rp-r)*(r-rm)/r**2; S=0-w
            neg=S<=0; rho=np.empty_like(S); rho[neg]=solve_ivp(lam0,[0,S[neg][0]],[1.],t_eval=S[neg][::-1],rtol=1e-11,atol=1e-14).y[0][::-1]
            rho[~neg]=solve_ivp(lam0,[0,S[~neg][-1]],[1.],t_eval=S[~neg],rtol=1e-11).y[0]
            rin=rho+a['rH'][0]-rp; P=a['prof']
            f=lambda y,R:float(np.interp(-R,-rin,y))
            rows.append([f(P[4],1.),f(P[4],.8),f(-np.log(P[6]),1.),f(P[2],1.),f(P[1]/P[5],1.),f(P[0],1.)])
        rows=np.array(rows); out[f'{name}_{h}']=rows.tolist()
        print(name,h,'vpi(r0=1)',['%.4g'%t for t in rows[:,0]],'\n      -log kap',['%.3f'%t for t in rows[:,2]],'alpha',['%.3g'%t for t in rows[:,3]],'r',['%.3f'%t for t in rows[:,5]],flush=True)
        json.dump(out,open('ampcheck.json','w'))
