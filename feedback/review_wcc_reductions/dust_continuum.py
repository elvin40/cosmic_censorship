# Referee check of the dust example with one smooth density/velocity profile (no test layers). G=c=1.
# LTB: R_tt=-m(a)/R^2, R(0,a)=a, R_t(0,a)=v(a). First shell crossing = first zero of R_a.
import numpy as np
from scipy.integrate import solve_ivp
def step(x): # smooth 0->1 on [0,1]
    x=np.clip(x,0,1); f=lambda y: np.where(y>0,np.exp(-1/np.maximum(y,1e-12)),0.); return f(x)/(f(x)+f(1-x))
G=np.linspace(0,14,28001); d=3e-3*G**2*(1-step((G-8)/5))                      # monotone density: homogeneous to a=8, smooth edge to 13
from scipy.interpolate import CubicSpline
C=CubicSpline(G,np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2)*(G[1]-G[0])]))
m =lambda a: float(C(min(a,14.)))+1e-3*a**3/(a+1000.)**3                      # plus thin positive halo, decreasing density
v =lambda a: -.2*step((a-900)/1200)
def run(a,T,h=1e-3):
    y0=[a,v(a),1.,(v(a+h)-v(a-h))/(2*h)]; ma=(m(a+h)-m(a-h))/(2*h); M=m(a)
    f=lambda t,y:[y[1],-M/y[0]**2,y[3],-ma/y[0]**2+2*M*y[2]/y[0]**3]
    trap=lambda t,y:y[0]-2*M
    cross=lambda t,y:y[2]
    trap.terminal=cross.terminal=True
    s=solve_ivp(f,(0,T),y0,rtol=1e-10,atol=1e-12,events=[trap,cross])
    return s.t_events[0],s.t_events[1],s.y[0,-1]
# outer labels: first crossing
best=min(((run(a,6000)[1][0],a,run(a,6000)[2]) for a in np.linspace(905,2095,239) if len(run(a,6000)[1])))
print('first shell crossing t=%.0f label a=%.0f areal radius=%.0f 2m/R=%.4f'%(*best,2*m(best[1])/best[2]))
# inner labels: trapped before any crossing?
bad=[a for a in np.concatenate([np.linspace(.5,30,60),np.linspace(35,900,60)]) if len(run(a,best[0])[1])]
print('labels 0.5..900 with a crossing before trapping (up to that time):',bad)
print('label 10 trapped at t=%.1f'%run(10.,100)[0][0])
# travel time to crossing from antipodal initial radius rho: bound rho+R+100
print('trace of the crossing past set contains ball of radius >= %.0f'%(best[0]-best[2]-100))
assert best[2]>100*2*m(best[1]) and best[0]-best[2]-100>200
