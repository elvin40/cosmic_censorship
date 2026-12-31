"""Operator norm of the resonant part Tb of R2 between dyadic blocks, one azimuth mode, polarization phases stripped: check of the rate (mu/nu)^{1/2-}.
Kernel k(n1,n2)=|c1-c2|/(1-cos th12) averaged over azimuth = |c1-c2|/|cos th1-cos th2| = 1 (exact), times 1/(1+sig*lam*exp(-x)), lam=c2/c1."""
import numpy as np
def norm(X,sig,n=48,mc=90):
    # x1 in [-X-1/2,-X+1/2], x2 in [-1/2,1/2]; c=2 e^{-y}, measure dc
    x1=-X+(np.arange(n)+.25)/n-.5; x2=(np.arange(n)+.75)/n-.5
    y=(np.arange(mc)+.5)*(X+8)/mc; c=2*np.exp(-y); wc=c*(X+8)/mc
    r=np.exp(x1[:,None]-x2[None,:]); K=np.empty((mc*n,mc*n))
    for i in range(mc):
        for j in range(mc): K[i*n:(i+1)*n,j*n:(j+1)*n]=np.sign(c[i]-c[j])*c[i]*r/(c[j]+sig*c[i]*r)*np.sqrt(wc[i]*wc[j])/n
    v=np.random.default_rng(0).normal(size=mc*n)
    for _ in range(60): v=K.T@(K@v);s=np.linalg.norm(v);v/=s
    return s**.5
for sig in (1,-1):
    a=[norm(X,sig,24,60) for X in (2,4,6,8)];b=[norm(X,sig,36,90) for X in (2,4,6,8)]
    print("sign",sig,"log(nu/mu)=2,4,6,8:",np.round(a,4),"finer",np.round(b,4),"local exponents",np.round(-np.diff(np.log(b))/2,3))
