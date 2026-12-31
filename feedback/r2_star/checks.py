"""R2_STAR checks. Conventions of r2/two_ray.py: nu=-r_u, lam=r_v, X=lam*nu/r^2, y=1+a."""
import sympy as sp, numpy as np
from scipy.integrate import quad, solve_ivp
a,th,ze=sp.symbols('a theta zeta',real=True); y=1+a
# d_sigma along a cone; own-clock derivative N on a ray
ds=lambda f: sp.diff(f,a)*y*(th**2-a)+sp.diff(f,ze)*(-a*ze-th)
Fp=2*ze**2+4/y; Sp=3*(1-a)**2/y+y*(ze+2*th/y)**2
# N=log(nu/r): N_v=(a-1)lam/r ; N_uv = X*[N(a)-(1-a)... ] computed from r_uv=-a lam nu/r:
# d_u((a-1)lam/r) = X*[ a_t + (a-1)(1-a) ],  a_t=y(a-ze^2) ; d_v(Fp nu/r)=X*[ds Fp+(a-1)Fp]
Nuv=y*(a-ze**2)-(1-a)**2
print('identity II residual:',sp.simplify(ds(Fp)+(a-1)*Fp-Nuv+Sp))
# exact flat homogeneous collapse K=1/3
u,v=sp.symbols('u v',real=True); et=(u+v)/2; R=(v-u)/2
r=R*sp.sqrt(-et); ph=sp.sqrt(3)/2*sp.log(-et); lam=sp.diff(r,v); nu=-sp.diff(r,u)
mu=1-4*lam*nu/(-et); A=sp.simplify(mu/(1-mu)); T=r*sp.diff(ph,v)/lam; Z=-r*sp.diff(ph,u)/nu
sub={a:A,th:T,ze:Z}; f=lambda e: sp.lambdify((u,v),e,'numpy')
J=f(Fp.subs(sub)*nu/r); N=f(sp.log(nu/r)); XS=f(Sp.subs(sub)*lam*nu/r**2)
u1,u2,v1,v2=-1.,-.35,-.3,-.05
B=lambda w: quad(lambda x:J(x,w),u1,u2,epsabs=1e-12)[0]+N(u1,w)-N(u2,w)
L=B(v2)-B(v1); Rr=-quad(lambda x:quad(lambda w:XS(w,x),u1,u2)[0],v1,v2)[0]
print('identity II integrated: left %.10f right %.10f'%(L,Rr)); assert abs(L-Rr)<1e-8
Q=lambda uu: N(uu,v1)-N(uu,v2)
print('Q(u2)-Q(u1)=%.5f <= J(v1)=%.5f'%(Q(u2)-Q(u1),quad(lambda x:J(x,v1),u1,u2)[0]))
# criterion on a scale-invariant annulus: eta=mu0*d/(1+d) versus d*log(1/d) (c1>=1)
d=np.linspace(1e-6,1/np.e,100000); print('max over delta<=1/e of eta/(delta log 1/delta), mu0=1: %.4f (<1: criterion silent)'%np.max(1/(1+d)/np.log(1/d)))
# static regular solutions phi=c*time: s=log r; theta=x/G (G=gbar, c=1), a_s=(1+a)(th^2-a), (log G)_s=a
s=solve_ivp(lambda s,q:[(1+q[0])*(np.exp(2*s-2*q[1])-q[0]),q[0]],(-12,60),[np.exp(-24)/3,0.],rtol=1e-11,atol=1e-14,dense_output=True)
S=np.linspace(-12,60,72001); aa=s.sol(S)[0]; C=np.concatenate([[0],np.cumsum((aa[1:]+aa[:-1])/2-1)*(S[1]-S[0])])
print('static: max a=%.4f, a(60)=%.6f'%(aa.max(),aa[-1]))
G=C-np.minimum.accumulate(C); print('static: sup of excess int(a-1) over all pairs of spheres = %.4f; length with |a-1|<.05 up to s=60: %.2f'%(G.max(),60-S[np.where(abs(aa-1)>.05)[0][-1]]))
# self-similar interiors, regular center, up to past cone 2x=G
def ss(K):
    k=np.sqrt(K)
    def g(s,q):
        t,a_,lG=q; x=np.exp(s); h=np.exp(lG)/2; z=t-x*(k+t)/h
        return [h*(a_*t+z)/(x-h),(1+a_)*(t*t-a_),a_]
    ev=lambda s,q: q[2]-np.log(2)-s-1e-7; ev.terminal=True
    x0=1e-5; o=solve_ivp(g,(np.log(x0),400),[k*x0,(k*x0)**2/3,0.],rtol=1e-10,atol=1e-13,events=ev,max_step=.05,method='LSODA')
    s_,a_=o.t,o.y[1]; c=np.concatenate([[0],np.cumsum((a_[1:]+a_[:-1]-2)/2*np.diff(s_))]); e=(c-np.minimum.accumulate(c)).max()
    on=s_[a_>.5]; return a_[-1],s_[-1]-on[0] if len(on) else 0,a_.max(),e
for K in (1/3,.6,.8,.9,.95,.98,.99): print('self-similar K=%.4f: a_C=%.4f, log-length of {a>1/2} inside C=%.2f, max a=%.3f, sup excess=%.3f'%((K,)+ss(K)))
# linear flow at a=1: ||exp(t(1+3J))f||_2 >= e^t||f||_2 on L^2(-inf,0]; J=(1+d)^-1
n=600; h=.03; Jm=np.tril(np.exp(-h*(np.arange(n)[:,None]-np.arange(n))))*h; Jm-=np.eye(n)*h/2
print('min eig of sym part of J (>=0): %.2e'%np.linalg.eigvalsh((Jm+Jm.T)/2).min())

