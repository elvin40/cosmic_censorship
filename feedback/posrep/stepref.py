"""Repeat of advc.py seed 2, family 'step', objective c3, with the final datum refined: is c1c3/c2^2 < 1/2 real? Also same label tracked across grids."""
import advc_f as a,time,sys
from advc_f import *
sd=2;g=np.random.default_rng(1002);b='step';k=2;t=time.time();x=g.normal(size=13);F=lambda x:max(ob(b,x,N,k)[0] for N in (161,241));y=F(x);st=.4
while time.time()-t<45:
    z=x+st*g.normal(size=13)*(g.random(13)<.5);u=F(z)
    if u<y: x,y=z,u;st*=1.4
    else: st*=.93
    if st<.01: st=.3
for N in (241,481,961,1921): print(N,ob(b,x,N,k),flush=True)
