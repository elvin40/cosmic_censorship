"""An-Zhang system (their eqs ode1-ode3), kappa^2=n/(n+2). Shoot from the center, parameter cT; report y at the past cone (zeta=1/2).
n=2: smooth at the cone iff y*=4/3 (log coefficient, sym_cone.py)."""
import numpy as np, sys
from scipy.integrate import solve_ivp
def rhs(t,v,k):   # ds=(1-2 zeta)dt
    y,z,g,s=v; q=1-2*z
    return [q*y*(g+k)*(3*g*z-2*g+k*z)/(1-z), q*(-(2*(g+k)**2+1-k*k)*z*z+((g+k)**2+1-k*k)*z),
            q*(g**3+(1/k+2*k)*g*g+g)-k*k*z*g-(1-z)/k*(1-1/y), q]
def start(cT,k,x0):
    x=x0; y=1-cT*x**2-2*cT*x**3; z=2*x-4*x*x+(2*cT+8-k*k)*x**3; g=k*x+(cT/k+k)*x*x+(3*cT/k+(cT+1)*k-k**3/2)*x**3
    return [y,z,g,np.log(x)]
def interior(cT,n=2.,x0=None,T=60,tol=1e-12):
    k=np.sqrt(n/(n+2)); x0=x0 or 1e-4/np.sqrt(1+abs(cT))
    e=lambda t,v,k:v[0]-1e-6; e.terminal=True
    return solve_ivp(rhs,[0,T],start(cT,k,x0),args=(k,),rtol=tol,atol=1e-14,method='DOP853',events=e)
if __name__=='__main__':
    n=float(sys.argv[1]) if len(sys.argv)>1 else 2.
    for cT in [.25,.2,.17,1/6,.16,.12,.05,0,-.1,-.3,-1,-3,-10,-30,-100,-300,-1e3,-3e3,-1e4,-1e5,-1e6]:
        o=interior(cT,n); print(cT,'t',round(o.t[-1],2),'y*',o.y[0,-1],'zeta',o.y[1,-1],'gamma',o.y[2,-1],'s*',o.y[3,-1],o.message[:30])
