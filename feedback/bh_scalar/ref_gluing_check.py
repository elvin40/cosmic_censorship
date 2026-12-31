"""Referee check of Lemma 4.1 (k=1): Omega^2=1 cone, r_vv=-r phi_v^2, (r r_u)_v=-(1-Lr^2)/4, (r phi_u)_v=-r_u phi_v."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
L=0.3; Rf=1.0; d0=0.05
def dbump(v,c):              # derivative of a bump supported in (c-.2,c+.2)
    x=(v-c)/.2
    return 0. if abs(x)>=1 else np.exp(1-1/(1-x*x))*(-2*x/(1-x*x)**2)/.2
def cone(th,eta):
    a=d0*np.array([np.cos(th),np.sin(th)]); pv=lambda v:a[0]*dbump(v,.25)+a[1]*dbump(v,.75)
    kw=dict(rtol=1e-10,atol=1e-13,max_step=.01)
    b=solve_ivp(lambda v,y:[y[1],-y[0]*pv(v)**2],[1,0],[Rf,-eta],**kw); r0,rv0=b.y[:,-1]
    y0=[r0,rv0,-r0*(1-L*r0**2/3)/(4*rv0),0.]
    f=solve_ivp(lambda v,y:[y[1],-y[0]*pv(v)**2,-(1-L*y[0]**2)/4,-y[2]/y[0]*pv(v)],[0,1],y0,**kw)
    return r0,rv0,f
for eta in (1e-3,1e-4,1e-5):
    rv=min(cone(t,eta)[1] for t in np.linspace(0,2*np.pi,13)); assert rv>0
    F=lambda t:cone(t,eta)[2].y[3,-1]
    assert abs(F(0.3)+F(0.3+np.pi))<1e-6*abs(F(0.3))+1e-9     # odd map
    ts=np.linspace(0,np.pi,13); Fs=[F(t) for t in ts]; i=next(i for i in range(12) if Fs[i]*Fs[i+1]<=0)
    th=brentq(F,ts[i],ts[i+1],xtol=1e-10); r0,rv0,f=cone(th,eta)
    r,rvv,rru,_=f.y[:,-1]; ru=rru/r; assert (f.y[2]<0).all() and f.y[0].max()<L**-.5
    m=r/2*(1-L*r*r/3+4*ru*rvv); assert 9*L*m*m<1
    rts=sorted(z.real for z in np.roots([-L/3,0,1,-2*m]) if z.real>0); rm=rts[0]
    assert rm>r        # final sphere is inside the event horizon
    print(f'eta={eta:.0e} min r_v(0)={rv:.4f} m={m:.6f} (limit {Rf/2*(1-L*Rf**2/3):.6f}) r_u(1)={ru:.3f} (r_- - R_f)/eta={(rm-r)/eta:.3f} (u*-u_H)/eta~{(rm-r)/eta/abs(ru):.3f}')
