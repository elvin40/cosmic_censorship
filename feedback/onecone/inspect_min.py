"""Structure of the minimizers: theta profile, share of A and of dg at d<1e-2, and the ratio after the inner part (d<1e-2) is removed."""
import json,numpy as np,jax.numpy as jnp
from slowpulse import *
D=[json.loads(l) for l in open('slowpulse.jsonl')];D=sorted([d for d in D if d['kind']=='hop'],key=lambda d:d['refined'])[:3]
for d in D:
    t=grid(d['eps'],400,d['hi']+1);l=np.log10(t);kn=np.linspace(d['lo'],d['hi'],len(d['y']));th=np.interp(l,kn,d['y'])*t**2/(t**2+d['eps']**2)
    r,g,A,q=value(jnp.array(t),jnp.array(th),d['Gset']);s=float(jnp.sqrt((q['ga'][-1000]/gam(jnp.array(t),jnp.array(th))[-1000])**2))
    i=np.searchsorted(t,1e-2);Pc=np.exp(-0) ;rem=-np.log(np.array(q['g'])+1e-300)
    print('eps',d['eps'],'A',float(A),'ratio',float(r),'A from d>1e-2: %.4g'%rem[i],'Q share d<1e-2: %.3g'%(float(q['Q'][i])/float(q['Qinf'])))
    print('  theta at log10 d:',[(round(float(k),1),float('%.3g'%(s*np.interp(k,kn,d['y'])))) for k in kn[::5]])
    for cut in(1e-3,1e-2): r2,_,A2,_=value(jnp.array(t),jnp.array(th*t**2/(t**2+cut**2)),d['Gset']);print('  inner part removed below',cut,': ratio %.4f A %.4g'%(float(r2),float(A2)))
