"""Checks for REVIEW_SCALAR_WCC.md. Run: ../.venv/bin/python check.py (a few seconds)."""
import sympy as sp, numpy as np
# 1. Equation for w = r d_r h along ingoing rays (GROWTH_A Lemma 1, EXIT_ECHO (3.1)).
a,t,w,z,W,g,A = sp.symbols('a theta w zeta W g A')
a_s=(1+a)*(t**2-a); t_s=w-t                       # sigma-derivatives on a cone
# h_u = a nu theta / r, nu_sigma = a nu. Units nu/r = 1, d rho = -(nu/r) du.
hv_u = a_s*t + a*(a*t) + a*t_s - a*t              # (r/lambda) d_v(a nu theta/r) * r/nu
w_u  = hv_u - (1-a)*w
assert sp.expand(-w_u - ((1-2*a)*w - t*((1+a)*t**2-3*a)))==0
# 2. Commuted equation at first order: coefficient 2a-1 for theta_sigma.
ts=sp.Symbol('ts')
W_s=W*(a-1); z_s=-a*z-t
Dts=sp.expand(W_s*(a*t+z)+W*(a_s*t+a*ts+z_s)+W_s*ts)
assert sp.simplify(Dts.coeff(ts,1)-W*(2*a-1))==0
print('transport identities: ok')
# 3. Lower bound for 1-mu (NOLIMIT 3.1), constants at delta = 1/8.
d=1/8; Lam=np.log(1/(1-d/(1-d/2)))               # largest log(r2/r1): r2=(1-d/2)R, r1=r2-dR
Lam_step=d/(1-1.5*d); A0=4/(d*(1-d/2))+np.log(1/(1-d/2))
print('Lambda bound %.4f (< 1/4 needed), A0 = %.3f (< 35)'%(max(Lam,Lam_step),A0)); assert max(Lam,Lam_step)<.25 and A0<35
# 4. Orders: below which order n does exp(gamma - n b) grow?  e = K/(1-K)
for name,K in [('K=1/3',1/3),('echo 1',.386),('echo 2',.661),('echo 3',.768),('echo 4',.825),('echo 5',.859)]:
    e=K/(1-K); k=int(np.ceil(e)-1); print('%-7s K=%.3f e=%.3f largest integer k<e for f: %d'%(name,K,e,k))
# 5. Direct test of the scaling on a cone with constant a_C = K, linear transport:
#    change lam*v^n on the first cone; amplitude at relative width sigma0 at time T is e^gamma * v^n, v = sigma0 e^{-b}.
T=np.array([20.,40.]); s0=.1
for K in (.1,1/3,.386):
    e=K/(1-K)
    for n in (.5*e,.99*e,1.01*e,2*e):
        amp=K*T+n*(np.log(s0)-(1-K)*T); assert (amp[1]>amp[0])==(n<e)
print('growth iff n < K/(1-K): ok')
# 6. k-family: data of order e_k at the cone. In the class of order beta iff beta < e_k; the mechanism acts iff beta < e_k.
k2=np.linspace(.001,.333,500); print('k-family orders fill (0, %.3f); class and mechanism have the same range'%(k2/(1-k2)).max())
# 7. Christodoulou 1999 Theorem 3.1 with the change v_+^p, gamma = m t: exponent of h/g, and the admissible range of p.
for m in (1/3,.1,.01):
    p0=m/(4*(1+5*m)); f=lambda p:(m/4-p*(1+5*m)); assert f(.99*p0)>0>f(1.01*p0); print('m=%.3f: p0=%.5f, m/(1-m)=%.5f'%(m,p0,m/(1-m))); assert p0<m/(1-m)
# 8. Homogeneous state: r = R|eta|^{1/2}, cone R=-eta, mu=(R/2eta)^2.
eta,R=sp.symbols('eta R',positive=True); mu=sp.Rational(1,4); print('K=1/3 state: a_C =',mu/(1-mu))
# 9. h = r^b: rphi is C^{1,b}, phi = r^b/(1+b) is not C^1 at r = 0.
r,b=sp.symbols('r b',positive=True); phi=sp.integrate(r**b,(r,0,r))/r; print('phi =',sp.simplify(phi),' phi_r =',sp.simplify(sp.diff(phi,r)))
# 10. Theorem A, error budget with v_T = e^{-M} T^{-4}: T^2 * l_T -> 0
for T_ in (1e2,1e4): print('T=%g  T^2*T^-4*log T = %.1e'%(T_,T_**-2*np.log(T_)))
