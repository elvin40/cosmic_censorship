"""Continuation from a violator: minimize A (or sup_v) subject to ratio<=lim, G<=Gmax."""
import sys,json,time,numpy as np
from scipy.optimize import minimize
from mild import make
import jax.numpy as jnp
target,size,lim,src,fn=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4],sys.argv[5];Gmax=float(sys.argv[6])
D=[json.loads(l) for l in open(src)];D=[d for d in D if d.get('refined',d.get('ratio'))<=lim and d['target']==target][:8]
R=[];T0=time.time();out=open(fn,'a')
for d in D:
    lo,hi=d['box'];nd=len(d['y'])
    if 'refined' in d:
        hi=hi+1;x=np.linspace(lo,hi,nd);y=np.array(d['y'])*(1+10**-x);y*=np.sqrt(1+0*x)
        # amplitude so that G=Gs
        vg,ev,_,_=make(target,size,lim,lo,hi,nd,500,1.);a=np.geomspace(1e-3,1e5,200);r=[(float(e[0]),float(e[1 if target=='I' else 3]),z) for z in a for e in [ev(jnp.array(z*y))]];ok=[q for q in r if q[0]<=lim and q[1]<=Gmax]
        if not ok: continue
        y=y*min(ok,key=lambda q:q[2])[2]
    else: y=np.array(d['y'])
    for lam in (1e3,1e4,1e2,1e3,1e4,1e5):
        vg,ev,_,_=make(target,size,lim,lo,hi,nd,500,lam,Gmax)
        F=lambda z:[np.nan_to_num(np.asarray(a,float),nan=1e9,posinf=1e9,neginf=-1e9) for a in vg(z)]
        r=minimize(F,y,jac=True,method='L-BFGS-B',options=dict(maxiter=600,maxfun=900));y=r.x
    a=make(target,size,lim,lo,hi,nd,2000,lam,Gmax)[1](y)
    q=dict(target=target,size=size,lim=lim,ratio=float(a[0]),G=float(a[1]),kap=float(a[4]['kap']),A=float(a[2]),sup=float(a[3]),E=float(a[4]['E']),box=[lo,hi],y=[float('%.6g'%z) for z in y]);R.append(q)
    out.write(json.dumps(q)+'\n');out.flush();print({k:(round(v,4) if isinstance(v,float) else v) for k,v in q.items() if k!='y'},'%.0fs'%(time.time()-T0),flush=True)
    if time.time()-T0>400:break
ok=[q for q in R if q['ratio']<=lim+.02];k='A' if size=='A' else 'sup'
if ok: b=min(ok,key=lambda q:q[k]);print(k,b[k],'x',b['box'],'y',[round(z,3) for z in b['y']])
