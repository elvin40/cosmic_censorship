from evans import A
from smooth_members import ystar,ext
from scipy.optimize import brentq
import numpy as np
for cT in (.166,.16,.14,-2.9,-3,-3.1):
    g=np.arange(.803,1.3,.02); v=[A(cT,l).real for l in g]
    print(cT,[round(brentq(lambda l:A(cT,l).real,g[i],g[i+1]),5) for i in range(len(g)-1) if v[i]*v[i+1]<0])
c=[-.2176353313,-12.78852672,-336.0417595,-8628.404371]
for b in ((-1e6,-1e5),(-2e7,-2e6)):
    z=brentq(lambda s:ystar(s)-4/3,*b,rtol=1e-10); o,sl,r,st=ext(z,60,2e-3); c.append(z); print('member',len(c)-1,z,'exterior y_end %.5f y_min %.5f zeta_end %.7f'%(r.y[0,-1],r.y[0].min(),r.y[1,-1]))
print('ratios',np.array(c[1:])/np.array(c[:-1]),'exp(pi)',np.exp(np.pi))
