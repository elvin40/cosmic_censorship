"""Is e^{-2K} C^1 in s with a simple zero at s*? Last ray V=1; V is first scaled so that the last ray is the first ray that fails (V below the focusing ray). Geometric grid to dl. G(s) = -d(e^{-2K})/dlog s = 2 kappa e^{-2K}: constant limit <=> simple zero, independent of the error of s*. aV = a at the last ray averaged over late cones."""
import sys,json,os;from core import *
from lastgeo import geo
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
FAM={'v':lambda v:v,'v^2':lambda v:v*v,'v^6':lambda v:v**6,'cos4':lambda v:np.cos(4*np.pi*v),'sin12':lambda v:np.sin(12*v),'pulse .7':lambda v:G(v,.7,.15),'v*pulse':lambda v:v*G(v,.95,.28),'step .5':lambda v:np.tanh((v-.5)/.05),'two':lambda v:G(v,.45,.12)-.7*G(v,.9,.1),'log last':lambda v:np.log(1.02-v),'log center':lambda v:np.log(v+.01)}
if __name__=='__main__':
    for nm,f in FAM.items():
        for n in ((40,80) if nm in('v','cos4','two') else (50,)):
            v=geo(n,1e-9);g=f(v);g=g-g[0];g/=np.ptp(g);s=thr(v,g,48);o=[]
            for m in np.arange(2,15):
                e=10**(-m/2.);N,R,pk=run(v,(1-e)*s*g,.9999)
                if N<len(v): continue
                K,k,T=R[:,-1];o.append((e,K,k*e,2*k*np.exp(-2*K),R[0].argmax()==N-1))
            o=np.array(o,float);d=dict(nm=nm,n=n,s=s,o=o.tolist());open('zero.jsonl','a').write(json.dumps(d)+'\n')
            print('%-10s n=%d rays %d s* %.6f last ray maximal: %s | K'%(nm,n,len(v),s,bool(o[:,4].all())),np.round(o[:,1],3).tolist(),'| kap*eps',np.round(o[:,2],3).tolist(),'| G',np.round(o[:,3],4).tolist(),flush=True)
