"""min over gam of psi/(a E^2 + E int_0^D e) on one cone, a=1. Negative = one-cone inequality fails for this mu."""
import sys;from cone import *;from scipy.optimize import minimize
def grid(D,n1=14,n2=14): return np.r_[0,D*np.geomspace(.02,1,n1),D+np.geomspace(.05*D,300*max(D,1),n2)],n1
def solve(D,mu,seeds=3):
    e,iD=grid(D);ej=jn.array(e)
    def F(x):
        g=x/jn.sqrt(ej[1:]);p,E,_=psi(g,ej,1.,iD,mu);G0=jn.r_[0,jn.cumsum(g**2*jn.diff(ej))];l=jn.diff(ej);ID=jn.sum(jnp_where(jn.arange(len(l))<iD,(E-(G0[1:]+G0[:-1])/2)*l));return p/(E**2+E*ID)
    vg=jax.jit(jax.value_and_grad(F));b=(9,None)
    for s in range(seeds):
        r=minimize(lambda x:[np.asarray(t,float) for t in vg(x)],np.random.default_rng(s).normal(size=len(e)-1),jac=True,method='BFGS',options=dict(maxiter=800))
        if r.fun<b[0]: b=(float(r.fun),r.x)
    return b
jnp_where=lambda c,x:jn.where(c,x,0.)
if __name__=='__main__':
    for mu in (.25,.5,.75,1.):
        print(mu,[(D,round(solve(D,mu)[0],4)) for D in (.03,.3,1.,3.,10.,100.)],flush=True)
