"""Checks of the lag function D_c (DRIFT.md 3.1) on random cone histories, and of the weighted propagator bounds used in Theorems 1 and 2."""
import numpy as np
rng=np.random.default_rng(1);dt=.01;A=3.;w=[]
for tr in range(300):
    n=4000;a=np.repeat(rng.uniform(0,A,n//50+1)*rng.integers(0,2,n//50+1)**rng.integers(0,2),50)[:n];b=np.r_[0,np.cumsum(1-a)*dt];t=np.arange(n+1)*dt
    lag=lambda c:(c*t-b)-np.minimum.accumulate(c*t-b)
    c=rng.uniform(.05,.9);c1=c/2;D,D1=lag(c),lag(c1);m=(A+3)/c1+1
    assert (D>=(1+(c-c1)/(c1+A))*D1-1e-9).all()
    i=rng.integers(0,n,400);j=rng.integers(0,n,400);i,j=np.minimum(i,j),np.maximum(i,j);T=t[j]-t[i];db=b[j]-b[i]
    assert (D[j]>=D[i]+c*T-db-1e-9).all()                                   # (3.1)
    assert (-D[j]-db+c*T/4<=-D[i]-.75*c*T+1e-9).all()                       # backward rays stay in the region
    assert (T-(m+1)*db-m*(D1[j]-D1[i])<=-2*T+1e-9).all()                    # Theorem 1 propagator with weight rho^m
    p=m-1;assert (T-(p+1)*db-p*(D1[j]-D1[i])<=-2*T+1e-9).all()              # Theorem 2
print('all inequalities hold on 300 histories')
