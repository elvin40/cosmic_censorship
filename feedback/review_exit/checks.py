# Independent checks for REVIEW_EXIT.md
import sympy as sp, numpy as np
# 1. Transport law of w=r j_r from the field equations, u-derivatives with x to the past (EXIT_SMALL 2.1)
a,b,r,mu,Q,J=sp.symbols('a b r mu Q J'); F=1-mu; C=a*mu/(r*F)
Qv=b*J-b*Q/r; Cv=a*b*(Q**2-2*mu)/(r**2*F)
Jx=(-Cv*Q-C*Qv)/b-C*J                      # from (bJ)_x=(j_x)_v
A=mu/F; w=r*J
dw=sp.simplify(w+r*(r*Jx/a))              # dw/dlog r along the ray, dr=a dx
assert sp.simplify(dw-((1-2*A)*w-Q*((1+A)*Q**2-3*A)))==0
# 2. (C_*)_v itself, from r_v=b, a_v=ab mu/(rF), 2m_v=bFQ^2
m=sp.symbols('m'); C2=a*(2*m/r)/(r*(1-2*m/r)); M=2*m/r
v=sp.diff(C2,a)*a*b*M/(r*(1-M))+sp.diff(C2,r)*b+sp.diff(C2,m)*b*(1-M)*Q**2/2
assert sp.simplify(v-a*b*(Q**2-2*M)/(r**2*(1-M)))==0
# 3. Static system: (rF Q)-law and mass; inward integration of the full family: m<0 at positive radius
from scipy.integrate import solve_ivp
for q0 in (1e-3,1e-2,.1,.5):
    for mu0 in (.01,.1,.5):
        f=lambda y,z:[z[0]/(1-2*z[1]*np.exp(y)), -(1-2*z[1]*np.exp(y))*z[0]**2/2*np.exp(-y)]  # y=-log r
        e=lambda y,z:z[1]; e.terminal=True
        s=solve_ivp(f,[0,80],[q0,mu0/2],events=e,rtol=1e-11,atol=1e-300,method='LSODA')
        assert len(s.t_events[0])==1; F1=1-2*s.y[1]*np.exp(s.t)
        print(f"static Q={q0} mu={mu0}: m=0 at r={np.exp(-s.t[-1]):.4f}, min F={F1.min():.2e}")
# 4. k-family against EXIT_SMALL 8.2
print("beta  k^2=beta/(1+beta)  mu_C=beta/(1+2beta)  largest omega allowed by 3w(1+b)<b")
for B in (.01,.05,.1,.25,.49): print(B,round(B/(1+B),4),round(B/(1+2*B),4),round(B/(3*(1+B)),4))
# 5. Theorem 3 (2.5): model with an unstable periodic orbit. Both orbits lie ON the orbit, so eps=0.
for t in (.3,.1,.03): print("phase shift",t,"P_u(B(0)-B(t))=",1-np.cos(t),"= O(|D|^2), but (2.5) with eps=0 says 0")
