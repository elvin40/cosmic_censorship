"""One-cone monotonicity of Q=c1c3-c2^2/2 and of c2 under restriction of the data to [u,1], multi-scale data (ref.py series, arrival of ray 1). Rate by difference u=0, u=d; E=int(h-mean)^2."""
import time;from taylor import *;from radv import grid
def pr(x,v,sc): l=np.log(1-v+sc);return sum(a*np.tanh((l-c)/.45) for a,c in zip(x,np.linspace(np.log(sc)+.6,-.2,13)))
def C(x,N,u,sc):
    A=np.arcsinh;v,vp=__import__('radv').mk(lambda v:.3*v+.7*(1-A((1-v)/(sc/3))/A(3/sc)),lambda v:.3+.7*3/sc/A(3/sc)/np.hypot((1-v)*3/sc,1),N);h=pr(x,u+(1-u)*v,sc);h=h-h[0];W=wser(v,vp,h,3,0)[:,-1];w=np.zeros(N);m=np.trapezoid(h,v);return W,np.trapezoid((h-m)**2,v)
def rate(x,N,sc,d=2e-3):
    s=1/np.ptp(pr(x,np.linspace(0,1,400),sc));x=x*s;(a,E),(b,_)=C(x,N,0,sc),C(x,N,d,sc);Q=lambda W:W[0]*W[2]-W[1]**2/2;return -(Q(b)-Q(a))/d/(E*a[2]),-(b[1]-a[1])/d/(E*a[0]),a[0]*a[2]/a[1]**2
if __name__=='__main__':
    g=np.random.default_rng(int(sys.argv[1]));T=float(sys.argv[2])
    for sc in (3e-3,1e-4):
        for w in (0,1):
            t=time.time();x=g.normal(size=13);F=lambda x:max(rate(x,N,sc)[w] for N in (161,201));y=F(x);st=.4
            while time.time()-t<T:
                z=x+st*g.normal(size=13)*(g.random(13)<.5);u=F(z)
                if u<y: x,y=z,u;st*=1.4
                else: st*=.93
                if st<.01: st=.3
            print('scale',sc,("-Q'/(E c3)","-c2'/(E c1)")[w],[('%.4f'%rate(x,N,sc)[w]) for N in (201,401,801)],'half step %.4f'%rate(x,801,sc,1e-3)[w],'R3 %.3f'%rate(x,401,sc)[2],flush=True)
