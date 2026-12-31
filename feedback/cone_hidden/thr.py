import numpy as np
from ext import run
for lam in(1.6,1.72608,1.8,1.9,-2.5):
    for n in(32,44,60):
        o=run(lam,n=n,r1=1e6); t=o['TH'][-1]; u=o['U'].reshape(8,n); Y=o['y']
        i=n//2; e=np.exp(u[0]+0.5*(1-Y**2)*u[1])/(1+o['rend']/2)
        print(lam,n,o['kind'],'%.5g'%o['rend'],'theta r/4 pole %.5f eq %.5f'%(t[-1]*o['rend']/4,t[i]*o['rend']/4),'min theta*(1+r/2) along run %.4f'%((o['TH']*(1+o['r'][:,None]/2)).min()),'res %.1e'%o['resend'],flush=True)
