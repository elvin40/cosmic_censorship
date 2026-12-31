"""Kasner (-1,2,2)/3: explicit invariant sections 9 t^{2/3}+a r^2=const (and +b x^2/t^{2}) of N; sign of the outgoing expansion."""
from kas_sec import *
import kas_sec
def th(n,F):
    _,_,x1,r1=coneO(n); al=(np.arange(n)+.5)*np.pi/n
    kas_sec.cut=lambda a,t:(t,x1*t**(4/3),r1*t**(1/3)); s=np.log(F(x1,r1)); s-=s.mean()
    al_,o,i,g=theta(n,lambda u:s); return o,i,g
if __name__=='__main__':
    for a in (0,.5,1,1.5,2,3,5):
        for b in (0,.5,1,2,4):
            o,i,g=th(128,lambda x,r:(1+a*r*r/9+b*x*x)**-1.5)
            if o.min()>0: print('a',a,'b',b,'theta_out min %.5f max %.5f, theta_in max %.4f, spacelike %s; n=256: %.5f'%(o.min(),o.max(),i.max(),g>0,th(256,lambda x,r:(1+a*r*r/9+b*x*x)**-1.5)[0].min()))
    for q in (-3,-2,-1.5,-1,-.75,-.5,.5,1,2):
        for a in (.05,.1,.2,.5,1,2,4):
            o,i,g=th(128,lambda x,r:(1+a*x*x)**q)
            if o.min()>0: print('x-type: q',q,'a',a,'min %.5f max %.5f in %.4f %s n=256 %.5f'%(o.min(),o.max(),i.max(),g>0,th(256,lambda x,r:(1+a*x*x)**q)[0].min()))
