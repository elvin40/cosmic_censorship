"""Polarized Gowdy tests for RESTRICTED_SCC_2.md: the averaged flux Phi, and the axis of S^2 x S^1."""
import numpy as np, sympy as sp, mpmath as mp

# Part 1: T^3, P = cos(theta) w(tau), w'' = -exp(-2 tau) w, w(0)=0, w'(0)=2 (limit velocity crosses 1 at isolated angles).
# m_tau = q - e^{-tau}|m_theta| (Godunov), q = min{((|P_tau|-1)^2+J^2)/4, 3/4}: lower bound for inf I, so Phi is an upper bound.
n = 8000; th = 2*np.pi*np.arange(n)/n; dx = th[1]; m = np.zeros(n); w, wd, tau = 0., 2., 0.
c, si = np.cos(th), np.sin(th); out = {}
marks = [0, 2, 5, 10, 20, 50, 100, 200, 400]
for T in marks:
    while tau < T-1e-12:
        e = np.exp(-tau); dt = min(0.5*dx/e, 0.01, T-tau)
        q = np.minimum(((abs(wd*c)-1)**2+(e*w*si)**2)/4, 0.75)
        L, R = (m-np.roll(m, 1))/dx, (np.roll(m, -1)-m)/dx
        m = m+dt*(q-e*np.maximum(np.maximum(L, 0), np.maximum(-R, 0)))
        h = tau+dt/2; wm, wdm = w+dt/2*wd, wd-dt/2*e*e*w
        w, wd, tau = w+dt*wdm, wd-dt*np.exp(-2*h)*wm, tau+dt
    out[T] = (m.min(), np.exp(-m).mean())
    print(f"tau={T:4d}  limit w'={wd:.4f}  min m={out[T][0]:.4f}  Phi/mu0={out[T][1]:.4f}  Phi*sqrt(tau)={out[T][1]*np.sqrt(T):.4f}")
assert out[400][0] < 0.2 and out[400][1] < 0.2 and abs(wd) > 1

# Part 2: S^2 x S^1, U = -Q0 - c(Q0 P0 - Q2 P2): coefficient p = 1 + c(1-P2(cos th)), p = 1 at both axes.
t, h = sp.symbols('t theta', positive=True); cc = sp.Rational(3, 10)
Q0 = -sp.log(sp.tan(t/2)); P2 = lambda u: (3*u**2-1)/2; Q2 = P2(sp.cos(t))*Q0-sp.Rational(3, 2)*sp.cos(t)
U = -Q0-cc*(Q0-Q2*P2(sp.cos(h)))
assert abs(sp.N((sp.diff(sp.sin(t)*U.diff(t), t)/sp.sin(t)-sp.diff(sp.sin(h)*U.diff(h), h)/sp.sin(h)).subs({t: .7, h: 1.1}))) < 1e-12
Ua = U.subs(h, 0); a, b = sp.sin(t)*sp.exp(-Ua), sp.exp(Ua)      # axis: totally geodesic surface, metric -a^2dt^2+b^2dx^2, A = ln sin t
KG = sp.diff(b.diff(t)/a, t)/(a*b); F = sp.lambdify(t, KG, 'mpmath'); mp.mp.dps = 80
print("axis p=1, p''!=0: Kretschmann = 12 K_G^2 ; K/ln^2 t:", [mp.nstr(12*F(mp.mpf(10)**-k)**2/mp.log(mp.mpf(10)**-k)**2, 6) for k in (4, 8, 16, 24)])
# control: c=0 is flat on p==1 only up to the regular Schwarzschild horizon value (bounded)
F0 = sp.lambdify(t, KG.subs(cc, 0) if False else sp.diff(sp.diff(sp.exp(-Q0), t)*sp.exp(-Q0)/sp.sin(t), t)/sp.sin(t), 'mpmath')
print("control p==1 (Schwarzschild horizon end): K:", [mp.nstr(12*F0(mp.mpf(10)**-k)**2, 6) for k in (2, 4, 8)])
# lower bound of P near and far from the axis, time u = -ln tan(t/2)
R = sp.sin(t)*sp.sin(h)
def Apm(s):
    Rp = R.diff(h)+s*R.diff(t); Rpp = R.diff(h, 2)+2*s*R.diff(h, t)+R.diff(t, 2); return (Rpp/2+R*(U.diff(h)+s*U.diff(t))**2)/Rp
At = (Apm(1)-Apm(-1))/2
ks = sp.lambdify((t, h), (sp.sin(t)*(At-U.diff(t)), sp.sin(t)*U.diff(t), sp.cos(t)-sp.sin(t)*U.diff(t)), 'mpmath')
mp.mp.dps = 40
for k in (1, 2, 3, 4):
    tt = mp.mpf(10)**-k; best = min((lambda v: (sum(v)-max(v)))(ks(tt, th_)) for th_ in
        [mp.mpf(x)*tt for x in (.013, .1, .3, .7, .97, 1.03, 1.5, 3, 7)]+[mp.mpf(i)/37 for i in range(3, 114)] if th_ > 0)
    print(f"t=1e-{k}: min over theta of P = {mp.nstr(best, 5)},  /(t^2 |ln t|) = {mp.nstr(best/(tt**2*abs(mp.log(tt))), 5)}")
