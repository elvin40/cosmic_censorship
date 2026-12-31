"""As vfirst.py, nodes clustered at the last ray, larger theta: is (V) on the first cone violated for large L0?"""
from vfirst import *
def grid(rng,n): return -np.r_[np.geomspace(rng,1e-3,n),0.]
for rng,n,cap in ((12.,60,3.),(12.,60,30.),(40.,90,10.)):
    x=jn.array(grid(rng,n));f=lambda z:(lambda t:(t[0]-t[1]+t[2])/(jn.abs(t[0])+jn.abs(t[1])+t[2]))(terms(cap*jn.tanh(z[:n]),z[n:],x));vg=jax.jit(jax.value_and_grad(f));o=[]
    for sd in range(8):
        g=np.random.default_rng(sd);z0=np.r_[g.normal(size=n)*g.uniform(.05,.6)/cap*3,g.normal(size=n)]
        R=minimize(lambda z:[np.nan_to_num(np.asarray(t,float),nan=9.) for t in vg(z)],z0,jac=True,method='L-BFGS-B',options=dict(maxiter=3000,maxfun=4000));t=terms(cap*jn.tanh(R.x[:n]),R.x[n:],x);o.append((round(float(R.fun),5),round(float(t[5]),1)))
        if sd==0 or R.fun<best[0]: best=(R.fun,R.x)
    print(rng,n,cap,sorted(o)[:5],flush=True)
    th=cap*np.tanh(best[1][:n]);ch=best[1][n:]/abs(best[1][n:]).max();L=np.cumsum(th**2*np.diff(np.array(x)));print('   log(r/v), L0, chi/theta:',[(round(float(x[i+1]),3),round(float(L[i]),2),round(float(ch[i]/th[i]),2)) for i in range(0,n,n//10)])
