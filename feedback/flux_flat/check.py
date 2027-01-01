"""Checks for FLUX_FLAT.md. Needs numpy, scipy, sympy. Singular end at t -> +inf, harmonic time, contraction positive.
Class A: h = sum a_i^2 w_i^2, x_i = log a_i, y_i = n_i a_i^2, N = a1 a2 a3, rates l_i = -x_i'."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp

# 1. Algebra
l1, l2, l3, y1, y2, y3, n1, M, D = sp.symbols('l1 l2 l3 y1 y2 y3 n1 M D', real=True)
lam, y = [l1, l2, l3], [y1, y2, y3]
Qk = l1*l2+l1*l3+l2*l3; Qy = (y1**2+y2**2+y3**2-2*y1*y2-2*y1*y3-2*y2*y3)/4
xdd = [((y2-y3)**2-y1**2)/2, ((y3-y1)**2-y2**2)/2, ((y1-y2)**2-y3**2)/2]
z = lambda e: sp.simplify(sp.expand(e)) == 0
k, f1 = l1+l2+l3, l2+l3
assert z(f1*(4*k-3*f1)-(l2-l3)**2-4*Qk)                 # (2.1)
assert z(-sum(xdd)+2*Qy)                                 # kappa' = -2Q
assert z(-(xdd[1]+xdd[2])-y1*(y2+y3-y1))                 # f1' = y1(y2+y3-y1)
assert z((xdd[1]-xdd[2])+(y2-y3)*(y2+y3-y1))             # D''
dQ = sum(sp.diff(Qy, y[i])*(-2*lam[i])*y[i] for i in range(3)); dQk = sum(sp.diff(Qk, lam[i])*(-xdd[i]) for i in range(3))
assert z(dQ-dQk)                                         # constraint is preserved
print('1 identities hold')

# 2. Exact families
u, r, l, m, K, W, c0 = sp.symbols('u r l m K W c0', positive=True)
S = 1+u+u**2; d = sp.symbols('d', positive=True)
assert z(1-u*(1+u)/S-1/S)
p3 = 1-1/S; dist2 = ((1+u)/S+u/S)**2                     # transverse shear^2, kappa = 1
assert z(dist2-(1/S)*(4-3/S)); print('2 Kasner: P = 1/(1+u+u^2) = dist^2/(4-3P)')
# LRS, a^2 = W, b^2 = B, constant curvature k0, connection curvature nu: horizon regular in W
t = sp.symbols('t'); nu, k0 = sp.symbols('nu k0', real=True)
w, B, wp, Bp = sp.symbols('w B wp Bp', real=True)        # wp = x1', Bp = x2'
acc1, acc2 = -nu**2*w**2/2, nu**2*w**2/2-k0*w*B
C = 2*wp*Bp+Bp**2-(nu**2*w**2/4-k0*w*B)
# constraint of the LRS system is preserved
Cdot = 2*acc1*Bp+2*wp*acc2+2*Bp*acc2-(nu**2*w**2*wp-k0*w*B*(2*wp+2*Bp))
assert z(Cdot)
# Taub-NUT family: b^2 = r^2+l^2, a^2 = 4 l^2 G, G = (-k0(r^2-l^2)+2mr)/(r^2+l^2), dt = -dr/(2 l G b^2), nu = 1
R, L, mm = sp.symbols('R L mm', positive=True)
G = (-k0*(R**2-L**2)+2*mm*R)/(R**2+L**2); b2 = R**2+L**2; a2 = 4*L**2*G; dt = lambda e: sp.diff(e, R)*(2*L*G*b2)
X1, X2 = dt(sp.log(a2))/2, dt(sp.log(b2))/2
assert z(dt(X1)+a2**2/2) and z(dt(X2)-(a2**2/2-k0*a2*b2)); print('2 Taub-NUT family solves the equations; integral of P = log(b0^2/b_h^2)')

# 3. Class A, all sign types
def rhs(t, Y, n):
    x, v = Y[:3], Y[3:6]; y = n*np.exp(2*x)
    acc = .5*np.array([(y[1]-y[2])**2-y[0]**2, (y[2]-y[0])**2-y[1]**2, (y[0]-y[1])**2-y[2]**2])
    return np.concatenate([v, acc, [-v.sum()+v.min()]])   # last: P = kappa - lambda_max
def start(x, d1, d2, n):
    y = n*np.exp(2*np.array(x)); Q = (y@y-2*(y[0]*y[1]+y[0]*y[2]+y[1]*y[2]))/4
    return np.array([*x, d1, d2, (Q-d1*d2)/(d1+d2), 0.])
def run(Y0, n, T, N=400):
    s = solve_ivp(rhs, (0, T), Y0, args=(np.array(n, float),), rtol=1e-10, atol=1e-12, method='DOP853', t_eval=np.linspace(0, T, N))
    Y = s.y; kap = -Y[3:6].sum(0); y = np.array(n)[:, None]*np.exp(2*Y[:3]); v = Y[3:6]
    Q = ((y**2).sum(0)-2*(y[0]*y[1]+y[0]*y[2]+y[1]*y[2]))/4
    assert abs(v[0]*v[1]+v[0]*v[2]+v[1]*v[2]-Q).max() < 1e-6
    return s.t, Y, kap
rng = np.random.default_rng(1)
for name, n in dict(I=(0, 0, 0), II=(1, 0, 0), VI0=(0, 1, -1), VII0=(0, 1, 1), VIII=(-1, 1, 1), IX=(1, 1, 1)).items():
    worst, vals = 9., []
    for _ in range(12):
        while True:
            Y0 = start(rng.uniform(-.6, .3, 3), -rng.uniform(.1, 1), rng.uniform(-1, .6), np.array(n)); kk = -Y0[3:6].sum()
            if kk > .2 and abs(Y0[3:6]).max() < 5: break
        t_, Y, kap = run(Y0, n, 300.); I = Y[6]
        worst = min(worst, (I-.5*np.log(kap[0]/kap)).min()); vals.append(I[-1])
    print(f'3 type {name:5s} I(300) min/max {min(vals):.3f} {max(vals):.3f};  min of I - 0.5 log(kappa0/kappa) = {worst:.2e}'); assert worst > -1e-6

# 4. Near Taub-NUT (axis 1 long): D0 = transverse distance from the LRS solution
print('4 type IX near Taub-NUT: D0, kappa1, f1 on the plateau, f1/(e/2kappa), t_exit, I_exit, log(kappa1/f1), lower bound 0.5 log(kappa1/4f1)')
for D0 in (.3, .1, .03, .01):
    x = np.array([-1.5, D0/2, -D0/2]); n = np.array([1, 1, 1]); e = -.02
    yy = np.exp(2*x); Q = (yy@yy-2*(yy[0]*yy[1]+yy[0]*yy[2]+yy[1]*yy[2]))/4; d1 = (Q-e*e)/(2*e)   # x2'=x3'=e
    if d1 > 0: e = -e; d1 = -d1
    Y0 = np.array([*x, d1, e, e, 0.]); ev = lambda t, Y, n: (-Y[4]-Y[5])+Y[3:6].sum()/4; ev.terminal = True; ev.direction = 1
    s = solve_ivp(rhs, (0, 4e5), Y0, args=(n.astype(float),), rtol=1e-9, atol=1e-11, method='DOP853', events=ev, dense_output=False)
    Y = s.y; kap = -Y[3:6].sum(0); f = -Y[4]-Y[5]; i = np.searchsorted(s.t, 4.); j = len(s.t)*2//3
    DD = Y[1]-Y[2]; dD = Y[4]-Y[5]; M2 = np.exp(2*(Y[1]+Y[2])); en = dD**2/2+M2*(np.cosh(2*DD)-1); act = en/np.sqrt(M2)
    Ii = Y[6, -1]-Y[6, i]
    print(f'  {D0:5.2f} {kap[i]:.3f} {f[i]:.3e} {f[i]/(en[i]/2/kap[i]):.3f} {s.t[-1]:9.1f} {Ii:.3f} {np.log(kap[i]/f[i]):.3f} {.5*np.log(kap[i]/4/f[i]):.3f}  plateau drift {abs(f[j]/f[i]-1):.1e}')
    assert Ii >= .5*np.log(kap[i]/4/f[i])

# 5. Gowdy, tau = -log t: lower bound over ALL causal curves, by dynamic programming in theta
def gowdy(A, q0, T, N=1024):
    th = 2*np.pi*np.arange(N)/N; h = th[1]
    d = lambda g: (8*(np.roll(g, -1)-np.roll(g, 1))-(np.roll(g, -2)-np.roll(g, 2)))/12/h
    dd = lambda g: (16*(np.roll(g, -1)+np.roll(g, 1))-(np.roll(g, -2)+np.roll(g, 2))-30*g)/12/h/h
    def F(s, Y):
        P, Q, p, q = Y; E = np.exp(-2*s); X = np.exp(2*P)
        return np.array([p, q, E*dd(P)+X*(q*q-E*d(Q)**2), E*dd(Q)-2*(p*q-E*d(P)*d(Q))])
    Y = np.array([0*th, q0*np.cos(th), A(th), 0*th]); s = 0.; m = 0*th; out = []; nxt = 1.; reach = 0.
    while s < T:
        ds = min(.4*h*np.exp(s), .004)
        k1 = F(s, Y); k2 = F(s+ds/2, Y+ds/2*k1); k3 = F(s+ds/2, Y+ds/2*k2); k4 = F(s+ds, Y+ds*k3); Y = Y+ds/6*(k1+2*k2+2*k3+k4)
        P, Q, p, q = Y; U = np.sqrt(p*p+np.exp(2*P)*q*q); J2 = np.exp(-2*s)*(d(P)**2+np.exp(2*P)*d(Q)**2)
        reach += ds*np.exp(-s)                              # curves move |dtheta| <= exp(-s) ds; overestimate by whole cells
        while reach > 0: m = np.minimum(m, np.minimum(np.roll(m, 1), np.roll(m, -1))); reach -= h
        m = m+ds*np.minimum(((U-1)**2+J2)/4, .75); s += ds
        if s >= nxt: out.append((round(s), round(float(m.min()), 4), round(float(U.min()), 3), round(float(U.max()), 3))); nxt += 1
    return out
for nm, A, q0 in (('two polarizations, P_tau = 2 cos', lambda th: 2*np.cos(th), 1.), ('polarized, P_tau = 2 cos', lambda th: 2*np.cos(th), 0.)):
    o = gowdy(A, q0, 12.); print('5 Gowdy,', nm, '(tau, min over curves, min|U|, max|U|):', o[1::2])
