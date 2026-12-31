import numpy as np,core2,adveta
from fractions import Fraction
for n,e4,h4 in ((1,4/3,0),(4,6.3843,-1.3837),(8,21.2564,-5.9041)):
    for N in (161,321,641):
        v=np.linspace(0,1,N);g=1-(1-v)**n;s=.05*core2.thr(v,g,20);R=core2.run(v,s*g)[1][:,-1];e,h,m=adveta.parts(R);print('1-(1-v)^%d'%n,N,'eta/K^2 %.4f (exact fourth order %.4f) entropy/K^2 %.4f (%.4f)'%(e/m,e4,h/m,h4),flush=True)
