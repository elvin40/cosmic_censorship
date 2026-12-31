"""Higher resolution for the admissible profiles P=1/(sin^2+d)."""
import warnings; warnings.filterwarnings('ignore')
import sys; sys.path.insert(0,'../cone_hidden')
import numpy as np, ext
for d,l in((3,None),(1,3.2662188310667233),(.3,2.04139215279622)):
    if l is None:
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()): 
            src=open('prof.py').read().split('for d in(1e9')[0]; exec(src)
        l=eig1(lambda y:1/(1-y*y+d))
    P=lambda y:1/(1-y*y+d)
    for n in(24,32,40,48):
        o=ext.run(l,P=P,n=n,r1=1e3); TH=o['TH']; q=np.min(TH*(1+o['r'][:,None]/2),axis=1); ok=np.argmax(q<0) if (q<0).any() else len(q)-1
        neg=TH[:, :]<0; j=np.argmax(neg.any(1)) if neg.any() else None
        print('d',d,'lam %.5f sup %.4f'%(l,2**.5*l/(1+d)),'n',n,o['kind'],'r_end %.4g'%o['rend'],'first r with theta<0:',None if j is None else '%.4g at y=%.2f'%(o['r'][j],o['y'][np.argmin(TH[j])]),'min before %.3f'%q[:max(ok,1)].min(),'res %.1e'%o['res'],flush=True)
