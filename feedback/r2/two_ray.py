"""Two-ray identity, checks. y=1+a, X=lam*nu/r^2 (nu=-r_u).
 (I)  (log(lam/r))_uv = -X*B,  B = 1-3a+y th^2
 (II) B = D[2th^2+4/y] - S, D[f] = f_t+(1-a)f (own clock of an ingoing ray), S = 3(1-a)^2/y + y(th+2ze/y)^2
 (III) d/du{ int_{v1}^{v2} F dlog r - log(lam/r)|_1 + log(lam/r)|_2 } = int (nu/r) S dlog r, F=2th^2+4/y"""
import sympy as sp, numpy as np
from scipy.integrate import quad, solve_ivp
a,th,ze=sp.symbols('a theta zeta'); y=1+a
dt=lambda f: sp.diff(f,th)*(a*th+ze)+sp.diff(f,a)*y*(a-ze**2)      # own-clock derivative, f(a,theta)
F=2*th**2+4/y; S=3*(1-a)**2/y+y*(th+2*ze/y)**2; B=1-3*a+y*th**2
print('(II) residual:',sp.simplify(dt(F)+(1-a)*F-S-B))
# compatibility of a_t and a_sigma, commutator [d_sigma, d_t]f = -(1-a) f_t - (1-a)... : d_s(W f_t)=W(d_s f_t-(1-a)f_t) and D d_s f = d_s(Df)+W_s d_s f
a_s=y*(th**2-a); z_s=-a*ze-th; a_t=y*(a-ze**2)
lhs=sp.diff(a_t,a)*a_s+sp.diff(a_t,ze)*z_s-(1-a)*a_t          # d_s(W a_t)/W
rhs=sp.diff(a_s,a)*a_t+sp.diff(a_s,th)*(a*th+ze)+(1-a)*a_s    # (D a_s - W_s a_s)/W
print('compatibility residual:',sp.simplify(lhs-rhs))
# exact time-dependent solution K=1/3 (flat homogeneous collapse): eta<0, g=|eta|(-deta^2+dR^2+R^2dO)
u,v=sp.symbols('u v',real=True); et=(u+v)/2; R=(v-u)/2
r=R*sp.sqrt(-et); ph=sp.sqrt(3)/2*sp.log(-et)
lam=sp.diff(r,v); ru=sp.diff(r,u)
om=1-(-4*lam*ru/(-et))                      # mu, 1-mu=g(dr,dr)=-4 r_u r_v/|eta| 
A=sp.simplify(om/(1-om)); T=sp.simplify(r*sp.diff(ph,v)/lam); Z=sp.simplify(r*sp.diff(ph,u)/ru)
print('a on past cone v=0:',sp.simplify(A.subs(v,0)))
print('field eqs residuals:',[sp.simplify(e) for e in (sp.diff(r,u,v)-A*lam*ru/r, sp.diff(A,v)*r/lam-(1+A)*(T**2-A), sp.diff(A,u)*(-r/ru)-(1+A)*(A-Z**2), sp.diff(T,u)*(-r/ru)-(A*T+Z))])
sub={a:A,th:T,ze:Z}
f=lambda e: sp.lambdify((u,v),e,'numpy')
print('(I) residual at a point:',float((sp.diff(sp.log(lam/r),u,v)+lam*(-ru)/r**2*B.subs(sub)).subs({u:-1.3,v:-.21})))
Ff=f(F.subs(sub)*lam/r); Sf=f(S.subs(sub)*lam*(-ru)/r**2); bf=f(sp.log(lam/r))
def I(uu,v1,v2): return quad(lambda x:Ff(uu,x),v1,v2,epsabs=1e-12)[0]
u0,u1,v1,v2=-1.,-.35,-.3,-.05
L=lambda uu: I(uu,v1,v2)-bf(uu,v1)+bf(uu,v2)
left=L(u1)-L(u0); right=quad(lambda x:quad(lambda w:Sf(w,x),u0,u1)[0],v1,v2)[0]
print('(III) left,right:',left,right); assert abs(left-right)<1e-8
# periodic cone data: mean of 1-a tuned to 0 -> G=oint e^b B dt must be <=0
def G(eps,P=3.,seed=0,n=4000):
    rng=np.random.default_rng(seed); c=rng.normal(size=6); t=np.linspace(0,P,n+1); w=2*np.pi/P
    eta=lambda s:sum(c[j]*np.cos((j+1)*w*s)+c[j+3]*np.sin((j+1)*w*s) for j in range(3))
    def run(k):
        z=lambda s:k*(1+eps*eta(s))
        # mu'=mu-z^2(1-mu): stable backward; theta'=a theta+z stable backward; integrate 12 periods backward
        g=lambda s,q:[(q[0]-z(s)**2*(1-q[0])),(q[0]/(1-q[0]))*q[1]+z(s)]
        s1=solve_ivp(g,(P,-14*P),[.5,-1.],rtol=1e-10,atol=1e-12).y[:,-1]
        s2=solve_ivp(g,(P,0),s1,t_eval=t[::-1],rtol=1e-10,atol=1e-12).y[:,::-1]
        return s2[0]/(1-s2[0]),s2[1]
    from scipy.optimize import brentq
    m=lambda k:np.trapezoid(1-run(k)[0],t)
    k=brentq(m,.5,1.5,xtol=1e-9); aa,tt=run(k); b=np.concatenate([[0],np.cumsum((1-(aa[1:]+aa[:-1])/2)*np.diff(t))])
    e=np.exp(b); return np.trapezoid(e*(1-3*aa+(1+aa)*tt**2),t),-np.trapezoid(e*(3*(1-aa)**2/(1+aa)+(1+aa)*(tt+2*k*(1+eps*eta(t))/(1+aa))**2),t),aa.min(),aa.max()
for eps in (0,.05,.2,.4):
    for sd in range(3): print('eps',eps,'seed',sd,'G=%.6f -int e^b S=%.6f a in [%.3f,%.3f]'%G(eps,seed=sd))
