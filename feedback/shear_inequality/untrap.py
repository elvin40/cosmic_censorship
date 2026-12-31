import warnings; warnings.filterwarnings('ignore')
import sys; sys.path.insert(0,'../cone_hidden')
import numpy as np, ext
from trap import cases
from scipy.optimize import minimize
def mn(c,l,P,n,r1,full=False):
    try: o=ext.run(l,P=P,c=tuple(c),n=n,r1=r1)
    except Exception: return 9.
    q=float(np.min(o['TH']*(1+o['r'][:,None]/2)))
    if full: return q,o['kind'],o['rend'],o['res'],o['resend']
    return -np.clip(q,-5,5)-(np.log10(o['rend']) if q<0 else 5)
for k,s0 in(('1',(-.15635,.0330857)),('0.3',(-.238,-.048)),('0.3',(-.12,.02))):
    l,d=cases[k]; P=lambda y:1/(1-y*y+d)
    s=minimize(mn,s0,args=(l,P,20,1e3),method='Nelder-Mead',options=dict(maxfev=40,xatol=1e-3,fatol=1e-3))
    print('d',k,'c',s.x,s.fun,flush=True)
    for n in(24,32,44): print('   n',n,mn(s.x,l,P,n,1e4,True),flush=True)
