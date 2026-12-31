"""Adversarial search against (B). Objective: smallest scaled Hankel eigenvalue divided by its first-cone scale (none), labels y>=ymin; larger value of two grids. idx 0: H0 2x2, 2: H1 2x2, 1: H0 3x3"""
import time;from hank import *;from radv import grid,prof
def ob(b,x,N,idx,ym=.1):
    v,vp=grid(b,N);h=prof(b,x,v);h=(h-h[0])/np.ptp(h);W=np.moveaxis(wser(v,vp,h,5),1,-1);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=10*(N-1)//120;M=(v[::2][:,None]>=ym)&(j>=i+g)&(j<N-2)&(W[...,0]>1e-7);I,J=np.nonzero(M);q=hk(W[I,J])[idx];q=np.where(np.isfinite(q),q,9);k=int(np.argmin(q));return float(q[k]),(round(float(v[2*I[k]]),3),round(float(v[J[k]]),4))
if __name__=='__main__':
    sd=int(sys.argv[1]);g=np.random.default_rng(sd+50);T=float(sys.argv[2])
    for b in ('cos','last','two'):
        for idx in (0,2,1):
            t=time.time();x=g.normal(size=13);F=lambda x:max(ob(b,x,N,idx)[0] for N in (121,161));y=F(x);st=.4
            while time.time()-t<T:
                z=x+st*g.normal(size=13)*(g.random(13)<.5);u=F(z)
                if u<y: x,y=z,u;st*=1.4
                else: st*=.93
                if st<.01: st=.3
            print(sd,b,('H0_2','H0_3','H1_2')[idx],[ob(b,x,N,idx) for N in (161,321,641)],flush=True)
