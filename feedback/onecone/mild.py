"""Minimize a size measure subject to a violation. size = 'A' or 'sup' (sup over inner rays v of G_v, kappa_v for target K). target I: ratio I/(QG)<=-eps with G<=Gmax. target K: I0/(Q kappa) <= c."""
import sys,json,time,numpy as np,jax,jax.numpy as jnp
from scipy.optimize import minimize
from core import *
from attack import start
def inner(t,ga):
    """K2 and S of h restricted to [0,v], v=s/(1+s): K2_v=b^2 int_0^s P(tau,s)/(s-tau)^2, S_v=(b^2/2v) int P^2/(s-tau)^2 dtau (a=1+tau)"""
    G2=cum(ga**2,t)+t[0]*ga[0]**2;J=cum(ga,t)+t[0]*ga[0];tt=jnp.r_[0,t];g2=jnp.r_[0,G2];j=jnp.r_[0,J]
    D=tt[None,:]-tt[:,None];ok=jnp.arange(len(tt))[None,:]>jnp.arange(len(tt))[:,None];Ds=jnp.where(ok,D,1.)
    P=jnp.where(ok,jnp.maximum(g2[None,:]-g2[:,None]-(j[None,:]-j[:,None])**2/Ds,0),0);f=P/Ds**2;f2=P**2/Ds**2
    w=jnp.diff(tt)[:,None];i=lambda f:jnp.sum(w*(f[1:]+f[:-1])/2,0)[1:]
    return (1+t)**2*i(f),(1+t)**3/t/2*i(f2)
def make(target,size,lim,lo,hi,nd,ng,lam,Gmax=1.):
    lt=jnp.linspace(lo-3,hi,ng)*jnp.log(10.);t=jnp.exp(lt);kn=jnp.linspace(lo,hi,nd)*jnp.log(10.)
    field=lambda y:jnp.interp(lt,kn,y)/t*(t/(1+t))          # y=(1+d) gamma = h-m1 : bounded at 0
    def ev(y):
        ga=field(y);q=allq(t,ga);G=q['kap']+q['E2']/2;Q=Qstable(q)
        r=I0stable(q)/(Q*q['kap']) if target=='K' else Istable(q)/(Q*G)
        k,S=inner(t,ga);sup=k if target=='K' else k+S
        return r,G,q['A'],jnp.max(sup),q,jnp.sum(sup**24)**(1/24) if False else jnp.max(sup)*jnp.mean((sup/jnp.max(sup))**40)**(1/40)
    def obj(y):
        r,G,A,sm,q,ss=ev(y)
        o=(A if size=='A' else ss)+lam*jnp.maximum(0,r-lim)
        return o+lam*jnp.maximum(0,(q['kap'] if target=='K' else G)-Gmax)
    return jax.jit(jax.value_and_grad(obj)),jax.jit(ev),t,field
if __name__=='__main__':
    target,size,lim,lam,nst,lo,hi,fn=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]),sys.argv[8];Gmax=float(sys.argv[9]) if len(sys.argv)>9 else 1.
    nd=int(8*(hi-lo))+1;ng=400
    vg,ev,t,_=make(target,size,lim,lo,hi,nd,ng,lam,Gmax);ev2=make(target,size,lim,lo,hi,nd,1600,lam,Gmax)[1]
    rng=np.random.default_rng(1);R=[];T0=time.time();out=open(fn,'a')
    for s in range(nst):
        if time.time()-T0>270: break
        y=start(rng,nd,lo,hi);y=y/np.abs(y).max()*10**rng.uniform(-.3,1.2)
        F=lambda z:[np.nan_to_num(np.asarray(a,float),nan=1e6,posinf=1e6,neginf=-1e6) for a in vg(z)]
        for _ in range(3): r=minimize(F,y,jac=True,method='L-BFGS-B',options=dict(maxiter=500,maxfun=700));y=r.x
        a=ev2(y);d=dict(target=target,size=size,lim=lim,obj=float(r.fun),ratio=float(a[0]),G=float(a[1]),kap=float(a[4]['kap']),A=float(a[2]),sup=float(a[3]),box=[lo,hi],y=[float('%.6g'%z) for z in y])
        R.append(d);out.write(json.dumps(d)+'\n');out.flush()
    R.sort(key=lambda d:d['obj'])
    for d in R[:5]: print({k:(round(v,4) if isinstance(v,float) else v) for k,v in d.items() if k!='y'})
    print('y',[round(z,3) for z in R[0]['y']],len(R),'%.0fs'%(time.time()-T0))
