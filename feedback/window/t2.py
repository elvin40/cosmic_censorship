# where do non-finite stops occur? control pulse, distance to threshold
import dn,ev,fold,numpy as np
P=fold.Plane(3.,fold.pulse(1,.3),fold.pulse(1,.3),400);h=P.b1;s=P.bis(h,.9,1.1)
for e in 10.**-np.arange(1,12.1,.5): o=P.run(s*(1+e)*h);q=P.run(s*(1-e)*h);print('%.1e'%e,o[0],round(o[4],3),'below',q[0],round(q[4],3))
