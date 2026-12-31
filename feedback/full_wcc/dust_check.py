# Lemaitre-Tolman-Bondi dust, G=c=1. r_tt = -M/r^2 per label. Checks the example in FULL_WCC_REDUCTION.md section 3.4:
# an inner ball is trapped early; much later two outer layers cross at r >> 2M, visible from infinity.
import numpy as np
from scipy.integrate import solve_ivp
def fall(r0,v0,M,T,ev=None):
    return solve_ivp(lambda t,y:[y[1],-M/y[0]**2],(0,T),[r0,v0],rtol=1e-10,atol=1e-10,events=ev,dense_output=True)
M,a=1.0,10.0
hit=lambda t,y:y[0]-2*M
hit.terminal=True
tb=fall(a,0,M,100,hit).t_events[0][0]           # boundary of the inner ball reaches r=2M
A=fall(1000,0,M,6000).sol; B=fall(2000,-.2,M+1e-3,6000).sol
ts=np.linspace(0,6000,60001); d=B(ts)[0]-A(ts)[0]; i=np.argmax(d<=0)
tc,rc=ts[i],A(ts[i])[0]
ray=lambda r0:(rc+r0)+2*2*M*np.log(1e4)+50      # generous travel time from radius r0 (antipodal) to r_c
print(f"inner ball trapped by t={tb:.1f}; crossing t={tc:.0f}, r={rc:.0f}, 2M/r={2*(M+1e-3)/rc:.4f}; travel time from r=1500: {ray(1500):.0f}")
assert d[0]>0 and i>0 and ray(1500)<tc and tb<60 and 2*M/rc<.01
print("ok")
