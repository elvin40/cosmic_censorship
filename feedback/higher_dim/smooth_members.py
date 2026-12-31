"""Smooth members for n=2: zeros of y*(cT)-4/3; exterior by smooth continuation through the cone."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from az_shoot import interior
k=np.sqrt(.5)
def ystar(cT,T=70): 
    o=interior(cT,T=T); return o.y[0,-1]
def fld(s,v):
    y,z,g=v
    return [y*(g+k)*(3*g*z-2*g+k*z)/(1-z),-(2*(g+k)**2+1-k*k)*z*z+((g+k)**2+1-k*k)*z,g**3+(1/k+2*k)*g*g+(1-k*k*z/(1-2*z))*g-(1-z)/(k*(1-2*z))*(1-1/y)]
def ext(cT,T,eps):
    o=interior(cT,T=60,tol=1e-13); q=lambda t:o.sol(t) 
    # local quadratic model in d=zeta-1/2 from interior points |d| in [eps,8eps], evaluated at +eps
    m=(abs(o.y[1]-.5)>eps)&(abs(o.y[1]-.5)<30*eps); d=o.y[1][m]-.5
    v=[np.polyval(np.polyfit(d,o.y[i][m],3),eps) for i in (0,2)]; sl=[np.polyfit(d,o.y[i][m],3)[-2] for i in (0,2)]
    st=o.y[3,-1]
    e1=lambda s,v:v[0]-1e-4; e2=lambda s,v:1-v[1]-1e-9; e1.terminal=e2.terminal=True
    r=solve_ivp(fld,[0,80],[v[0],.5+eps,v[1]],rtol=1e-11,atol=1e-13,method='DOP853',events=[e1,e2])
    return o,sl,r,st
br=[(-.3,-.1),(-20,-10),(-500,-300),(-10000,-3000)]
if __name__=='__main__':
    for i,b in enumerate(br):
        c=brentq(lambda c:ystar(c)-4/3,*b,xtol=1e-12*abs(b[0]),rtol=1e-13)
        for eps in (3e-3,1e-3):
            o,sl,r,st=ext(c,60,eps); 
            print(i,'cT %.10g'%c,'s* %.8f'%st,'dy/dzeta,dgamma/dzeta at cone %.6f %.6f'%tuple(sl),'| exterior: ds %.3f y_end %.6f y_min %.6f y_max %.6f zeta_end %.8f gamma_end %.6f'%(r.t[-1],r.y[0,-1],r.y[0].min(),r.y[0].max(),r.y[1,-1],r.y[2,-1]))
