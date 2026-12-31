"""The explicit pair of 4.4."""
from nf import *
for N in (401,801,1601):
    v=np.linspace(0,.66,N);I=pulse(v,.1,.3);J=pulse(v,.4,.6);a,Ka,ia=cls(v,[.2305*J]);b,Kb,ib=cls(v,[.2311*J+.1*I]);print(N,'data 2:',a,ia,'| data 1:',b,'max K %.4f, constraint %.1e'%(Kb.max(),ib))
