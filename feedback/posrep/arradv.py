"""Infimum of c1c3/c2^2 at arrival of the last ray V=1 (all rays included via the last ray only), reference code, five families, two grids in the objective."""
import time;from taylor import *;from radv import grid,prof
def ob(b,x,N):
    if b=='center': v,vp=clus(1.,N,0.,1e-3,.7);h=sum(a*np.tanh((np.log(v+1e-300)-c)/.45) for a,c in zip(x,np.linspace(-6,-.3,13)));h[0]=h[1]=-sum(x) if False else h[1]
    else: v,vp=grid(b,N);h=prof(b,x,v)
    h=(h-h[0])/np.ptp(h);W=wser(v,vp,h,3,0)[:,-1];return W[0]*W[2]/W[1]**2,W[1]/W[0]**2
g=np.random.default_rng(int(sys.argv[1]));T=float(sys.argv[2])
for b in ('last','cos','two','step'):
    t=time.time();x=g.normal(size=13);F=lambda x:max(ob(b,x,N)[0] for N in (121,161));y=F(x);st=.4
    while time.time()-t<T:
        z=x+st*g.normal(size=13)*(g.random(13)<.5);u=F(z)
        if u<y: x,y=z,u;st*=1.4
        else: st*=.93
        if st<.01: st=.3
    print(b,[tuple(np.round(ob(b,x,N),4).tolist()) for N in (161,321,641,1281)],flush=True)
