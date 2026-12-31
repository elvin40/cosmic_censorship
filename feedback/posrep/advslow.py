"""(B) on the class that refuted (V) in LOCALV.md: slow core over many e-folds and later pulses, all labels."""
from advB import *
import sys
idx=int(sys.argv[1]);T=float(sys.argv[2]);g=np.random.default_rng(idx+9)
F=lambda x:max(ob('slow',x,N,idx,0.)[0] for N in (161,241))
t=time.time();x=g.normal(size=13);y=F(x);st=.4
while time.time()-t<T:
    z=x+st*g.normal(size=13)*(g.random(13)<.5);u=F(z)
    if u<y: x,y=z,u;st*=1.4
    else: st*=.93
    if st<.01: st=.3
print(('H0_2','H0_3','H1_2')[idx],[ob('slow',x,N,idx,0.) for N in (241,481,961,1921)],flush=True)
