"""Claim 3, direct test. Exterior of the past cone; the interior is exact homogeneous collapse. Rays y=r/r_c, t=-log r_c, ghat=g/gb(cone).
dy/dt=y-gbh, dh/dt=(gh-gbh)(h-phi)/y; on the cone phi=t/sqrt3, theta=sqrt3, gh=4/3, gbh=1. Data h=h_F+c*(y-1)^alpha (continuous; alpha>=3 is C^2 across)."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid as ct
Yh=(2/3*3**-.5)/.5**1.5
def hF(y):                                      # at t=0; cone s=1/2
    s=np.array([brentq(lambda s:s*np.sqrt(1-s)-v*.5**1.5,.4999999,2/3,xtol=1e-16) for v in y]); return -(3**.5/2)*np.log((1-s)/.5)+(3**.5/2)*s/(1-1.5*s)
def geo(y,h,t):
    Y=np.r_[1.,y];Hh=np.r_[t/3**.5+3**.5,h]; ph=(t/3**.5+np.r_[0,ct(Hh,Y)])/Y; th=Hh-ph; g=4/3*np.exp(np.r_[0,ct(th*th/Y,Y)]); gb=(1+np.r_[0,ct(g,Y)])/Y; return ph[1:],th[1:],g[1:],gb[1:]
def run(c,al,n=1200,tend=12.,mustop=.9):
    y=1+np.geomspace(1e-11,.03,n); h=hF(y)+c*(y-1)**al; t=0.;out=[];nxt=0.
    f=lambda y,h,t:(lambda q:(y-q[3],(q[2]-q[3])*q[1]/y))(geo(y,h,t))
    while t<tend:
        q=geo(y,h,t); mu=1-q[3]/q[2]; i=np.argmax(mu>mustop) if (mu>mustop).any() else None
        if t>=nxt: out.append((round(t,2),y[-1] if i is None else y[i],mu[-1] if i is None else mu[i],q[1][-1] if i is None else q[1][i])); nxt+=2.
        if i is not None: y,h=y[:i+1],h[:i+1]; q=geo(y,h,t)
        if len(y)<60: break
        dt=.004*600/n
        a=f(y,h,t);b=f(y+dt/2*a[0],h+dt/2*a[1],t+dt/2); y,h=y+dt*b[0],h+dt*b[1]; t+=dt
        if y[0]>1+1e-3: break
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(0.,3.),(3e3,3.),(-3e4,3.),(5.,1.),(-20.,1.),(-5.,.75),(-5.,.6)]
    s9=(lambda m:2*m/(1+2*m))(.9**.5); print('homogeneous: mu=0.9 at y=%.5f, trapped sphere at y=%.5f'%(s9*(1-s9)**.5/.5**1.5,Yh))
    with Pool(9) as P:
        for N in (600,1200):
            for (c,al),r in zip(J,P.starmap(run,[(c,al,N) for c,al in J])): print('n',N,'c %g alpha %g:'%(c,al),' '.join('t%.0f y=%.4f mu=%.3f |'%q[:3] for q in r),flush=True)
