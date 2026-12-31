"""Referee checks for SLAB_CAUCHY 2.2-2.3. Independent of slab_cauchy/check.py.
1. Kerr cones by direct integration of Hamilton's equations (L=0,K=a^2 sin^2 th_*), derivative by central differences.
2. Outgoing-traced past null cones on a 2+1 model metric with |Omega g| ~ 1/r and d_t g ~ r^{-1-delta} (the third bound of (S')(a) violated):
   does det d(t,phi)/d(v,theta) stay near its value at r=R, and are t_theta*phi_v and t_v*phi_theta - det small separately?"""
import numpy as np
from scipy.integrate import solve_ivp
def theta_inf(a, ths, X=1e-7):
    rp = 1+np.sqrt(1-a*a); K = (a*np.sin(ths))**2
    def f(s, y):                       # Mino time, outwards; th''= -(1/2) d/dth (a^2 sin^2 th) (regular at the turning point)
        r, th, p = y; D = r*r-2*r+a*a
        return [np.sqrt((r*r+a*a)**2-K*D), p, -a*a*np.sin(th)*np.cos(th)]
    ev = lambda s, y: y[0]-1/X
    ev.terminal = True
    return solve_ivp(f, [0, 10], [rp, ths, 0.], rtol=1e-11, atol=1e-13, events=ev).y[1, -1]
m = (9,)
for a in (.1, .5, .9, .999, 1.):
    for t in np.linspace(.02, np.pi/2-.02, 25):
        h = 1e-4; d = (theta_inf(a, t+h)-theta_inf(a, t-h))/2/h; q = np.sin(theta_inf(a, t))/np.sin(t); m = min(m, (min(d, q), a, t))
print("1. min over r=infinity of dtheta/dtheta_*, sin ratio: %.4f at a=%.3f, theta_*=%.2f (claimed >= 0.40)" % m); assert m[0] > .4
# --- 2. metric -(1-A)dt^2+(1+A)dr^2+r^2 dphi^2 ; ell = p_phi/p_r
de = .5
def A(t, r, p): return .8*np.cos(p)/r+.8*np.sin(t+2*p)/r**(1+de)
def Ad(t, r, p): return .8*np.cos(t+2*p)/r**(1+de), -.8*np.cos(p)/r**2-.8*(1+de)*np.sin(t+2*p)/r**(2+de), -.8*np.sin(p)/r+1.6*np.cos(t+2*p)/r**(1+de)
def rhs(r, y):
    t, p, l = y; a = A(t, r, p); at, ar, ap = Ad(t, r, p)
    # H = (-pt^2/(1-a)+pr^2/(1+a)+pp^2/r^2)/2 = 0, pr=1 scale; past-directed outward ray: dt/dr<0
    pt = np.sqrt((1-a)*(1/(1+a)+l*l/r**2)); rd = 1/(1+a); td = -pt/(1-a); pd = l/r**2
    dpt = (pt**2/(1-a)**2+1/(1+a)**2)/2     # -dH/da
    return [td/rd, pd/rd, (ap*dpt-l*(ar*dpt+l*l/r**3))/rd]
R = 50.
def ray(v, th, r1):                    # at r=R: t=v-R, phi=th+0.3 sin th, ell=.5 cos th (order one, nondegenerate)
    return solve_ivp(rhs, [R, r1], [v-R, th+.3*np.sin(th), .5*np.cos(th)], rtol=1e-9, atol=1e-10, method="DOP853").y[:, -1]
for r1 in (2e2, 2e3):
    w = np.zeros(4)
    for th in np.linspace(.3, 6, 7):
        for v in (100.3, 102.1):
            h = 1e-3; Yv = (ray(v+h, th, r1)-ray(v-h, th, r1))/2/h; Yt = (ray(v, th+h, r1)-ray(v, th-h, r1))/2/h
            det = Yv[0]*Yt[1]-Yt[0]*Yv[1]; d0 = 1+.3*np.cos(th)
            w = np.maximum(w, [abs(det/d0-1), abs(Yt[0]), abs(Yv[1]), abs(Yt[0]*Yv[1])])
    print("2. r=%.0e: sup|det/det_R-1|=%.4f  sup|t_theta|=%.2f  sup|phi_v|=%.4f  sup|t_theta phi_v|=%.4f" % (r1, *w))
# --- 3. same, but phi_v of order ONE at r=R (so t_theta*phi_v is of order log r): is the determinant still controlled?
def ray(v, th, r1):
    return solve_ivp(rhs, [R, r1], [v-R, th+.3*np.sin(th)+.4*np.sin(v)*np.cos(th), .5*np.cos(th)], rtol=1e-9, atol=1e-10, method="DOP853").y[:, -1]
for r1 in (2e2, 2e3):
    w = np.zeros(2)
    for th in np.linspace(.3, 6, 6):
        for v in (100.3, 101.2, 102.1):
            h = 1e-3; Yv = (ray(v+h, th, r1)-ray(v-h, th, r1))/2/h; Yt = (ray(v, th+h, r1)-ray(v, th-h, r1))/2/h
            det = Yv[0]*Yt[1]-Yt[0]*Yv[1]; d0 = 1+.3*np.cos(th)-.4*np.sin(v)*np.sin(th)
            w = np.maximum(w, [abs(det/d0-1), abs(Yt[0]*Yv[1])])
    print("3. r=%.0e: sup|det/det_R-1|=%.4f while sup|t_theta phi_v|=%.3f" % (r1, *w)); assert w[0] < .25
