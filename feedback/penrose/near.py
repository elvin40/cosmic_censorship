"""Small second hole close to a large one, no free functions: R = margin/beta as the small mass goes to zero.
z-distance 2 is fixed, so the large horizon approaches the small hole when mu1 -> 4 (mu1/2 -> 2)."""
import numpy as np
from solver import Data, margin
for chi1,chi2 in ((0,0),(.5,0),(.5,.7),(.5,-.7)):
    for mu1 in (2.5,3.,3.4,3.7):
        o=[]
        for mu2 in (.1,.05,.025):
            a=chi1; m=1/np.sqrt(1-a*a)*mu1
            p=dict(mu1=mu1,mu2=mu2,J1=a*m*m,J2=chi2*(mu2/np.sqrt(1-chi2**2))**2,kerr1=(m,a*m) if a else None,kerr2=(mu2/np.sqrt(1-chi2**2),chi2*mu2/np.sqrt(1-chi2**2)) if chi2 else None)
            try:
                d=Data(p,44,44); h=d.horizon(0,56)
                o.append('%s beta %.2e margin %.3e R %.3f'%(h[1][:3],h[2][1][0]/h[0],margin(d,h)[0],margin(d,h)[0]/(h[2][1][0]/h[0])) if h[1]=='separate' else 'common')
            except Exception as e: o.append(str(e)[:30])
        print(chi1,chi2,mu1,' | '.join(o),flush=True)
