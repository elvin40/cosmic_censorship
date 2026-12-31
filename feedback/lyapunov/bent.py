"""Setting B: entropy of the distribution of blueshift gain dB=q/y dtau over a window of the generator (width 6 in tau). The shear profile is free, so both signs occur. Exact cones: Kasner."""
import numpy as np
from scipy.integrate import solve_ivp
def run(sh,T=20): # sh(tau)=S shear value prescribed; y from the vertex-free initial value y=1 at tau=0
    t=np.linspace(0,T,4001); y=solve_ivp(lambda t,y:y*y-y+sh(t)**2/2,[0,T],[.95],t_eval=t,rtol=1e-9,max_step=.05).y[0]; return t,y,sh(t)**2/2/y
def H(t,p,w=1200):
    o=[]
    for i in range(w,len(t),40): q=p[i-w:i+1]; d=t[1]-t[0]; q=q/(q.sum()*d)+1e-300; o.append(-(q*np.log(q)).sum()*d)
    return np.array(o)
b=lambda t,c,w,a:a*np.exp(-((t-c)/w)**2)
for name,sh in (('narrow then broad pulse',lambda t:b(t,5,.4,.5)+b(t,12,2,.4)),('broad then narrow pulse',lambda t:b(t,5,2,.4)+b(t,13,.4,.5))):
    t,y,p=run(sh); h=H(t,p); d=np.diff(h); print(name,'y in [%.2f,%.2f]'%(y.min(),y.max()),'entropy of dB on a window: first %.2f, last %.2f, min %.2f max %.2f; total up %.2f, total down %.2f'%(h[0],h[-1],h.min(),h.max(),d[d>0].sum(),-d[d<0].sum()))
