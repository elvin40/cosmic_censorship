"""Inequality (V) on the first cone (limit y->0): S/y -> X=mean over [0,v] of Y=e^L-1, S_v/y -> w=(Y-X)/v.
(V): 2 w2 X0 - w1 X1 + w0 X1^2/(2 X0) >= 0. theta, chi piecewise constant in log r (n cells), core L=0. Minimizes 2w2 - w1 rho + w0 rho^2/2 (rho=X1/X0), divided by rho^2 w0^2 or by the sum of absolute terms."""
import numpy as np,jax,jax.numpy as jn,sys;from scipy.optimize import minimize
jax.config.update('jax_enable_x64',True)
q,qw=np.polynomial.legendre.leggauss(6);q=(q+1)/2;qw=qw/2
def terms(th,ch,x):   # x=log r nodes, last = log v
    l=jn.diff(x)[:,None];c=lambda f:jn.r_[0.,jn.cumsum(f*l[:,0])][:-1,None];s=l*q[None];r=jn.exp(x[:-1,None]+s-x[-1])
    a,b=th[:,None],ch[:,None];L0=c(th**2)+a*a*s;L1=c(2*th*ch)+2*a*b*s;L2=c(ch**2)+b*b*s
    Y=lambda L0,L1,L2:(jn.expm1(L0),jn.exp(L0)*L1,jn.exp(L0)*(L2+L1**2/2))
    X=[jn.sum(l*qw[None]*r*z) for z in Y(L0,L1,L2)]
    E=Y(*(jn.sum(f*l[:,0]) for f in (th**2,2*th*ch,ch**2)));w=[e-z for e,z in zip(E,X)];rho=X[1]/X[0]
    return 2*w[2],w[1]*rho,w[0]*rho**2/2,w[0],rho,jn.sum(th**2*l[:,0])
if __name__=='__main__':
    for rng,n in ((6.,24),(30.,60)):
        x=jn.linspace(-rng,0,n+1)
        for nm,ob in (('rel to rho^2 w0^2',lambda t:(t[0]-t[1]+t[2])/(t[4]**2*t[3]**2)),('rel to terms',lambda t:(t[0]-t[1]+t[2])/(jn.abs(t[0])+jn.abs(t[1])+t[2]))):
            f=lambda z:ob(terms(3*jn.tanh(z[:n]),z[n:],x));vg=jax.jit(jax.value_and_grad(f));o=[]
            for sd in range(8):
                g=np.random.default_rng(sd);z0=np.r_[g.normal(size=n)*g.uniform(.1,.8),g.normal(size=n)]
                R=minimize(lambda z:[np.asarray(t,float) for t in vg(z)],z0,jac=True,method='L-BFGS-B',options=dict(maxiter=1500));t=terms(3*jn.tanh(R.x[:n]),R.x[n:],x);o.append((round(float(R.fun),4),round(float(t[5]),2)))
            print(rng,n,nm,o,flush=True)
