import numpy as np
from prof import P;from major import B2
for n,(R,h,hp) in P.items():
    x=np.linspace(0,R,200001);d=x[1]-x[0];print(n,'sup|h\'\'|',abs(np.diff(hp(x))/d).max(),'<=',B2[n],'hp vs diff',abs(np.diff(h(x))/d-hp((x[1:]+x[:-1])/2)).max(),'h\'(0)',hp(0.))
