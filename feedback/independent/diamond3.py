"""Affine distance (from the center point eta=1, equal initial direction) to the first theta=0 on the outgoing cone: g_eps against Kasner; and the late behaviour of D."""
import warnings;warnings.filterwarnings('ignore')
from diamond import *
from scipy.integrate import solve_ivp
def Dcone(e,t,fr):
    # integrate geodesic + variation in s with ODE; unknown eta,rho, d/dt numerically by 3 rays at equal eta handled analytically: use cone() for (rho,z) and quadrature for s
    s_,c_=np.sin(t),np.cos(t);D=[];S=[]
    for h in fr:
        c=lambda tt:np.array(cone(1.,h,tt,e));d=1e-4;r,z=c(t);dr,dz=(8*(c(t+d)-c(t-d))-(c(t+2*d)-c(t-2*d)))/12/d
        G=h**4+e*e*r**4;H=h*h+e*e*r*r;A=e*r*r*h*h*(r*r-h*h)/H;pp=H/G*A*A+r*r*h*h*G/H;D.append((r*r*h*h*dz*dz+pp*G*dr*dr)**.25/s_**.5);y=h+(1-h)*x_;S.append((1-h)*(w_*np.array([(b**4+e*e*cone(1.,b,t,e)[0]**4)/np.sqrt(s_*s_+c_*c_*b**6) for b in y])).sum())
    return np.array(S),np.array(D)
from scipy.interpolate import CubicSpline as CS
fr=np.linspace(.97,.03,60)
for q in (.1,.2,.35,.5,.65,.8,.95):
    t=q*np.pi/2;o=[]
    for e in (0.,.1,.3,.6,1.):
        S,D=Dcone(e,t,fr);m=np.isfinite(S)&np.isfinite(D);f=CS(np.r_[0,S[m]],np.r_[0,D[m]]);s=np.linspace(.01,S[m][-1],4000);d=f(s,1);i=np.where(d<0)[0];o.append((s[i[0]] if len(i) else np.nan,fr[m][-1],f))
    s0=o[0][0];print('angle %.2f*90deg: affine distance to theta=0:'%q,' '.join('%.6f'%x[0] for x in o),'| (D_eps-D_0)/eps^2 at .5,.9,1,1.05,1.1 of it, eps=.3:',np.round([(o[2][2](s0*a)-o[0][2](s0*a))/.09 for a in (.5,.9,1.,1.05,1.1)],6))
