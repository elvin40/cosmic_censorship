"""Adversarial minimization, gradient based, many restarts. target I: I/(Q G) at G=Gs ; target K: I0/(Q kappa) at kappa=Gs. Amplitude eliminated exactly."""
import sys,json,time,numpy as np,jax,jax.numpy as jnp
from scipy.optimize import minimize
from core import *
def make(target,Gs,lo,hi,nd,ng,Amin=0.,Amax=None):
    lt=jnp.linspace(lo-3,hi,ng)*jnp.log(10.);t=jnp.exp(lt);kn=jnp.linspace(lo,hi,nd)*jnp.log(10.)
    def field(y):
        ga=jnp.interp(lt,kn,y)/jnp.maximum(t,10.**lo)*jnp.where(lt>kn[-1],0,1)          # y = d*gamma, scale-free
        q=allq(t,ga);
        if target=='K': s2=Gs/q['kap']
        else: s2=2*Gs/(q['kap']+jnp.sqrt(q['kap']**2+2*q['E2']*Gs))
        return ga*jnp.sqrt(s2)
    def ratio(y):
        q=allq(t,field(y));G=q['kap']+q['E2']/2
        r=I0stable(q)/(Qstable(q)*q['kap']) if target=='K' else Istable(q)/(Qstable(q)*G)+(1. if target=='G' else 0.)
        return r,q
    def obj(y):
        r,q=ratio(y);r=r+10*jnp.maximum(0,Amin-q['A'])/max(Amin,1.)
        if Amax: r=r+10*jnp.maximum(0,q['A']/Amax-1)
        return r
    return jax.jit(jax.value_and_grad(obj)),jax.jit(ratio),t,field
def start(rng,nd,lo,hi):
    x=np.linspace(lo,hi,nd);k=rng.integers(6);y=np.zeros(nd)
    if k==0: y=rng.standard_normal(nd)*np.exp(-((x-rng.uniform(lo+1,hi-1))/rng.uniform(.2,2))**2)
    elif k==1:
        for _ in range(rng.integers(1,5)): y+=rng.standard_normal()*np.exp(-((x-rng.uniform(lo+.5,hi-.5))/rng.uniform(.05,1))**2)
    elif k==2: a,b=rng.uniform(-1,1.5),rng.uniform(-3,0);c=rng.uniform(lo,hi);y=np.where(x<c,10**(a*(x-c)),10**(b*(x-c)))
    elif k==3: c=rng.uniform(lo,hi);y=np.cos(rng.uniform(1,12)*(x-c))*np.exp(-np.abs(x-c)*rng.uniform(.3,3))
    elif k==4: y=np.where((x>(c:=rng.uniform(lo,hi-1)))&(x<c+rng.uniform(.1,3)),1.,0)+1e-3*rng.standard_normal(nd)
    else: y=rng.standard_normal(nd)*10**(-.5*np.abs(x))
    return y+1e-4*rng.standard_normal(nd)
if __name__=='__main__':
    target=sys.argv[1];nst=int(sys.argv[2]);out=open(sys.argv[3],'a');box=[(-4,4)] if len(sys.argv)<5 else [tuple(map(float,sys.argv[4].split(',')))]
    Gl=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [.01,.3,1.];Al=[float(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else [0.,1.,10.,100.]
    Ax=[float(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else [None]
    for lo,hi,Amax in [(*b,m) for b in box for m in Ax]:
        for Gs in Gl:
            for Am in Al:
                nd=int(8*(hi-lo))+1;vg,ratio,t,_=make(target,Gs,lo,hi+1,nd,int(300*(hi-lo+4)),Am,Amax);rf=make(target,Gs,lo,hi+1,nd,int(1500*(hi-lo+4)),Am)[1];rng=np.random.default_rng(int(Gs*100+Am*7));R=[];t0=time.time()
                for s in range(nst):
                    y=start(rng,nd,lo,hi)
                    try: r=minimize(lambda z:[np.asarray(a,float) for a in vg(z)],y/np.abs(y).max(),jac=True,method='L-BFGS-B',options=dict(maxiter=400,maxfun=600))
                    except Exception as ex: continue
                    if np.isfinite(r.fun): R.append((float(r.fun),r.x))
                R.sort(key=lambda z:z[0]);y=R[0][1];
                for _,y in R:      # best profile whose refined value agrees with the coarse one
                    a,q=rf(y)
                    if abs(float(a)-_)<.05*(1+abs(_)): break
                d=dict(target=target,G=Gs,Amin=Am,Amax=Amax,box=[lo,hi],best=[round(z[0],4) for z in R[:4]],refined=float(a),A=float(q['A']),E=float(q['E']),kap=float(q['kap']),Q=float(q['Qinf']),y=[float('%.4g'%z) for z in y/np.abs(y).max()])
                out.write(json.dumps(d)+'\n');out.flush();print({k:v for k,v in d.items() if k!='y'},'%.0fs'%(time.time()-t0),flush=True)
