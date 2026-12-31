"""Route (b): I = I[g=1] + int (g-1)P' M. Sign of each part, minimized over profiles (NUMERICAL)."""
import numpy as np,jax,jax.numpy as jnp
from scipy.optimize import minimize
from core import *;from attack import start
lo,hi,nd,ng=-3,3,49,2000;lt=jnp.linspace(lo-3,hi+1,ng)*jnp.log(10.);t=jnp.exp(lt);kn=jnp.linspace(lo,hi+1,nd)*jnp.log(10.)
def parts(y,G):
    ga=jnp.interp(lt,kn,y)/jnp.maximum(t,10.**lo);q=allq(t,ga);s2=2*G/(q['kap']+jnp.sqrt(q['kap']**2+2*q['E2']*G));q=allq(t,ga*jnp.sqrt(s2))
    M=Mker(q);tot=Istable(q)*jnp.exp(q['A']);one=.5*(q['E2']-q['E']**2)+tr(q['Pp']*M,t);return (one/(q['kap']*q['E']),tr((q['g']-jnp.exp(-q['A']))*q['Pp']*M,t)/(-jnp.expm1(-q['A'])*q['kap']*q['E'])   # same quadrature, normalized by eps
        ,q['A'],tot/(q['kap']*q['E']))
rng=np.random.default_rng(0)
for G in (.01,1.):
    for w in (0,1):
        o=jax.jit(jax.value_and_grad(lambda y:parts(y,G)[w]+1e-2*jnp.maximum(0,parts(y,G)[2]-20)));best=None
        for s in range(20):
            r=minimize(lambda z:[np.nan_to_num(np.asarray(a,float),nan=1e3) for a in o(z)],start(rng,nd,lo,hi),jac=True,method='L-BFGS-B',options=dict(maxiter=300))
            if best is None or r.fun<best.fun: best=r
        p=parts(best.x,G);print('G',G,'minimize',['I[g=1]/(kE)','int(g-1)P1 M/(eps k E)'][w],'-> I[1] %.4g  slope %.4g  A %.4g  total %.4g'%tuple(map(float,p)),flush=True)
