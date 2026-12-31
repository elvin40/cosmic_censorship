"""Is Q(u)=c1c3-c2^2/2 of the data on [u,1] nonincreasing in u? search for -Q'(0)<0 (then dilation/restart gives all u). Also same for c2 alone."""
from w6 import *;import numpy as np,time,sys
from arrmin import f
g=np.random.default_rng(int(sys.argv[1]));T=float(sys.argv[2])
def rate(c):
    h=FP([fmpq(int(round(a*2**16)),2**16) for a in c]);r4,r6,E,W2,W4=rates(h);W6=W(h,3);q=E*W6+W2*r6-W4*r4;Q=W2*W6-W4*W4/2
    return f(q)/(f(E)*f(W6)),f(r4)/(f(E)*f(W2)),f(r6)/(f(E)*f(W4))
for d in (2,3,4,6):
    Cb=[np.polynomial.chebyshev.Chebyshev.basis(k,domain=[0,1]).convert(kind=np.polynomial.Polynomial).coef for k in range(1,d+1)];mk=lambda x:sum(np.r_[a*b,np.zeros(d+1-len(b))] for a,b in zip(x,Cb))
    for w in (0,1,2):
        t=time.time();x=g.normal(size=d);y=rate(mk(x));st=.3
        while time.time()-t<T:
            z=x+st*np.abs(x).max()*g.normal(size=d);u=rate(mk(z))
            if u[w]<y[w]: x,y=z/np.abs(z).max(),u;st*=1.4
            else: st*=.93
            if st<1e-4: st=.2
        print('deg',d,('-Q\'/(E c3)','-c2\'/(E c1)','-c3\'/(E c2)')[w],'min %.4f'%y[w],np.round(x,3).tolist(),flush=True)
