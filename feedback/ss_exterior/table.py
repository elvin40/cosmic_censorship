"""Trapped-sphere position s*=log(r/r_C) of the smooth self-similar exterior, at two settings (precision, series start, step)."""
import json
from mpmath import mp, mpf, sqrt, quad, polyval, log
from smooth_ext import series, step
Z=json.load(open('../counting/smooth_zeros.json')); G=[989,5888,-928,10496,-4540,10496,-928,5888,989]
def trap(K,rho0,N,h,NT):
    k=sqrt(K);q=1-K;w=series(K,N)[::-1];r=rho0;x=r*polyval(w,r)/k
    s=quad(lambda y:1/(1-y*(1+2*polyval(w,y)+polyval(w,y)**2/K)),[0,rho0])
    while True:
        hh=h; r1,x1=step(r,x,k,q,h,NT)
        if r1<=0:
            lo,hi=mpf(0),h
            for _ in range(60):
                m=(lo+hi)/2
                if step(r,x,k,q,m,NT)[0]>0: lo=m
                else: hi=m
            hh=lo
        s+=hh*sum(a*step(r,x,k,q,hh*j/8,NT)[0] for j,a in enumerate(G))/28350
        r,x=step(r,x,k,q,hh,NT)
        if r1<=0: return s,x
for n in range(15):
    out=[]
    for dps,a in ((40,('0.02',50,'0.02',24)),(60,('0.01',50,'0.0125',30))):
        mp.dps=dps; K=mpf(Z[str(n)]) if n else mpf(1)/3
        out.append(trap(K,mpf(a[0]),a[1],mpf(a[2]),a[3]))
    print('n=%2d kappa=%8.4f  s*=%.10f  r*/r_C=%.6f  X*=%+.6f  difference of settings %.1e %.1e'%(n,K/(1-K),out[1][0],mp.exp(out[1][0]),out[1][1],abs(out[0][0]-out[1][0]),abs(out[0][1]-out[1][1])),flush=True)
print('exact n=0: r/r_C at mu=1 is sqrt? homogeneous: area radius ratio',end=' ')
# cone u: eta0-r0... on outgoing cone from center (eta=-1,r=0): |eta|=1-r; C at r=|eta|=1/2; mu=1 at r=2|eta|: r=2/3; R=|eta|^(1/2) r
print('%.10f'%(log((mpf(1)/3)**.5*mpf(2)/3)-log(mpf('.5')**1.5)))
