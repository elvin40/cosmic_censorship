"""Adversarial search for c3<0 or c4<0 at all labels (fixed y): objective min over labels of c3*c1/c2^2 or c4*c1^2/c2^3; larger value of two grids."""
import time;from taylor import *;from radv import grid,prof
def ob(b,x,N,k):
    v,vp=grid(b,N);h=prof(b,x,v);h=(h-h[0])/np.ptp(h);W=wser(v,vp,h,k+1);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];M=(i>=6)&(j>=i+10*(N-1)//120)&(j<N-2)&(W[:,0]>1e-9)&(W[:,1]>1e-3*W[:,0]**2)
    with np.errstate(all='ignore'): r=np.where(M,W[:,k]*W[:,0]**(k-1)/W[:,1]**k,9e9)
    q=np.unravel_index(np.argmin(r),r.shape);return float(r[q]),(float(v[2*q[0]]),float(v[q[1]]))
sd=int(sys.argv[1]);g=np.random.default_rng(sd);T=float(sys.argv[2])
for b in ('last','cos','two','step'):
    for k in (2,3):
        t=time.time();x=g.normal(size=13);F=lambda x:max(ob(b,x,N,k)[0] for N in (121,161));y=F(x);st=.4
        while time.time()-t<T:
            z=x+st*g.normal(size=13)*(g.random(13)<.5);u=F(z)
            if u<y: x,y=z,u;st*=1.4
            else: st*=.93
            if st<.01: st=.3
        print(sd,b,'c%d'%(k+1),[tuple(np.round((a:=ob(b,x,N,k))[0:1]+a[1],4)) for N in (161,321,641)],flush=True)
