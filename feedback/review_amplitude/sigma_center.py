"""(4.1) with sigma(0)=0 is not a unique solution. Two solutions with sigma->0 at xi=0, at K=1/3 (no rate above 1).
Regular: sigma=O(xi^5). Singular branch: sigma~3 G^2/xi. In s=sigma/R^2: s'=(E-s)^2/E-2Ps."""
import numpy as np
from scipy.integrate import solve_ivp
def run(K,sing,e=1e-3,X=12):
    q=1-K; w0=K*e+(-2*K*K+K*(q+K)+2*K*K)/3*e*e; P0=1/(e+(q+K)*e*e); E0=((w0*(1+P0)-K)/(w0+K))**2
    def f(x,y):
        w,P,s,L=y; E=((w*(1+P)-K)/(w+K))**2; return [2*K*(1-w)+P*w*(w*w/K+2*w-1),-2*q*P-P*P*(1+2*w+w*w/K),(E-s)**2/E-2*P*s,P]
    ev=lambda x,y:y[2]-1e4; ev.terminal=True
    return solve_ivp(f,[e,X],[w0,P0,E0*(1+3/e) if sing else 0.,np.log(e)],rtol=1e-10,atol=1e-14,method='LSODA',events=ev)
for K in (1/3,.4,.5):
    for sing in (0,1):
        r=run(K,sing); R=np.exp(r.y[3]); sig=r.y[2]*R**2; Gc=(R[-1]*(1-K)/(1+K))**2
        print('K %.4f %s: sigma(1e-3)=%.1e, end xi=%.2f, sigma/G_c^2 at end %s'%(K,'singular branch' if sing else 'regular',sig[0],r.t[-1],'infinite (blow-up)' if r.t[-1]<11.9 else '%.4f'%(sig[-1]/Gc)))
