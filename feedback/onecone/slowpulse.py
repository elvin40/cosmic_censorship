"""Data class of LOCALV.md Section 2: theta slowly varying over many log scales near the center + a later pulse of opposite sign.
Input is theta(log r); beta=theta/(1+d), U=-int_d^inf beta/tau, gamma=beta+U. Evaluates (I): I/(Q G), amplitude set by G."""
import sys,json,time,numpy as np,jax,jax.numpy as jnp
from scipy.optimize import minimize
from core import *
def gam(t,th):
    be=th/(1+t);U=-(tail(be/t,t)+th[-1]*jnp.log1p(1/t[-1]));return be+U
def value(t,th,G=None):
    ga=gam(t,th);q=allq(t,ga)
    if G is not None:
        s2=2*G/(q['kap']+jnp.sqrt(q['kap']**2+2*q['E2']*G));q=allq(t,ga*jnp.sqrt(s2))
    g=q['kap']+q['E2']/2;return Istable(q)/(Qstable(q)*g),g,q['A'],q
def P(r,eps,B,x=.9,sg=.22,A=1.7e-5,c=.0067): return x*r**2/(r**2+eps**2)*A**2/(r**2+A**2)+B*np.exp(-(np.log(r/c)/sg)**2)
def grid(eps,n=400,hi=5): return np.geomspace(eps*1e-3,10.**hi,int(n*(hi-np.log10(eps)+3)))
def make(lo,hi,eps,G,Amin,per=8,n=150):
    """theta knots on [10^lo,10^hi] in d, constant continuation of the first knot down to eps (r^2/(r^2+eps^2) cut)"""
    t=jnp.array(grid(eps,n,hi+1));kn=jnp.linspace(lo,hi,int(per*(hi-lo))+1);l=jnp.log10(t);cut=t**2/(t**2+eps**2)
    th=lambda y:jnp.interp(l,kn,y)*cut
    def obj(y): r,g,A,q=value(t,th(y),G);return r+10*jnp.maximum(0,Amin-A)/Amin
    return jax.jit(jax.value_and_grad(obj)),jax.jit(lambda y:value(t,th(y),G)[:3]),kn
if __name__=='__main__':
    mode=sys.argv[1];out=open('slowpulse.jsonl','a')
    if mode=='given':
        for nm,eps,d in(('P',6e-27,-35),('Q',4e-59,-87)):
            for lab,B in(('data B=1',1.),('direction B=d',d),('B=-1',-1.),('B=-3',-3.)):
                for G in(None,1.,.1):
                    r=[]
                    for n in(200,800): t=grid(eps,n);v=t/(1+t);a=value(jnp.array(t),jnp.array(P(v,eps,B)),G);r.append(float(a[0]))
                    z=dict(kind='given',data=nm,lab=lab,G=float(a[1]),A=float(a[2]),ratio=r);print(z,flush=True);out.write(json.dumps(z)+'\n')
        # small state t (L0 up to 30..100), narrow pulse at r=pv (LOCALV 2.2)
        for x,eps in((1.,1e-13),(1.,1e-59),(.7,1e-59)):
            for B in(-.7,-2,.7,-8):
                for p in(.01,.3):
                    t=grid(eps,400);v=t/(1+t);a=value(jnp.array(t),jnp.array(P(v,eps,B,x,.1,p/30,p)),None);b=value(jnp.array(t),jnp.array(P(v,eps,B,x,.1,p/30,p)),1.)
                    z=dict(kind='narrow',x=x,eps=eps,B=B,p=p,own=[float(q) for q in a[:3]],G1=[float(q) for q in b[:3]]);print({k:([float('%.4g'%i) for i in q] if isinstance(q,list) else q) for k,q in z.items()},flush=True);out.write(json.dumps(z)+'\n')
    else:
        eps,G,Amin,lo,hi=map(float,sys.argv[2:7]);nst=int(sys.argv[7]);vg,ev,kn=make(lo,hi,eps,G,Amin);ev2=make(lo,hi,eps,G,Amin,n=600)[1];rng=np.random.default_rng(int(Amin));R=[];t0=time.time();k=np.array(kn)
        for s in range(nst):
            c=rng.uniform(lo+.5,hi-.5);cA=rng.uniform(lo,c);y=1/(1+10**(2*(k-cA)))+rng.choice([-1,-1,1])*10**rng.uniform(-1,1.5)*np.exp(-((k-c)/rng.uniform(.08,.8))**2)+.05*rng.standard_normal(len(k))
            r=minimize(lambda z:[np.nan_to_num(np.asarray(a,float),nan=1e3) for a in vg(z)],y,jac=True,method='L-BFGS-B',options=dict(maxiter=400,maxfun=500));R.append((float(r.fun),r.x))
            if time.time()-t0>130: break
        R.sort(key=lambda z:z[0]);a=ev2(R[0][1]);z=dict(kind='opt',eps=eps,Gset=G,Amin=Amin,lo=lo,hi=hi,starts=len(R),best=[round(i[0],4) for i in R[:4]],refined=float(a[0]),A=float(a[2]),y=[float('%.6g'%i) for i in R[0][1]]);out.write(json.dumps(z)+'\n');print({k:v for k,v in z.items() if k!='y'},'%.0fs'%(time.time()-t0),flush=True)
