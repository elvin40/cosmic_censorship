"""Checks for LOW_REGULARITY_WCC.md. Floating point, no error bounds."""
import numpy as np
from math import log

# 1. Corrugation identity: (1/n+G1')^2 - G2'^2 = 1/n^2 - a^2, both with zero mean oscillation.
n, a = 1.3, 0.5
r0 = np.sqrt(1/n**2 - a**2)
ph = np.linspace(0, 2*np.pi, 4001)[:-1]
lo, hi = 0.0, 20.0
for _ in range(200):                       # solve I0(alpha) = 1/(n r0)
    al = (lo+hi)/2
    lo, hi = (al, hi) if np.cosh(al*np.cos(ph)).mean() < 1/(n*r0) else (lo, al)
g1, g2 = r0*np.cosh(al*np.cos(ph)) - 1/n, r0*np.sinh(al*np.cos(ph))
assert abs(g1.mean()) < 1e-12 and abs(g2.mean()) < 1e-12
assert np.abs((1/n+g1)**2 - g2**2 - (1/n**2 - a**2)).max() < 1e-12

# 2. A full corrugation step on a curved surface patch: metric error is O(1/lambda).
#    X(x,y,z) = (x,y,z, .2 sin x cos y) in R^{3,1}, nu = dx, constant a.
eta = np.diag([1., 1, 1, -1])
def X0(p): x, y, z = p; return np.array([x, y, z, .2*np.sin(x)*np.cos(y)])
def dX0(p, h=1e-5): return np.array([(X0(p+h*e)-X0(p-h*e))/(2*h) for e in np.eye(3)])
def frame(p):
    D = dX0(p); P = D@eta@D.T; Pi = np.linalg.inv(P); nn = np.sqrt(Pi[0, 0])
    e = (Pi[0]@D)/nn
    w = np.array([-.2*np.cos(p[0])*np.cos(p[1]), .2*np.sin(p[0])*np.sin(p[1]), 0, -1])
    N = -w; N = N/np.sqrt(-N@eta@N)
    return P, nn, e, N
def Xl(p, lam, a=.5, K=400):
    P, nn, e, N = frame(p); r0 = np.sqrt(1/nn**2-a*a)
    lo, hi = 0., 10.; c = np.cos(ph[::10])
    for _ in range(60):
        al = (lo+hi)/2
        lo, hi = (al, hi) if np.cosh(al*c).mean() < 1/(nn*r0) else (lo, al)
    s = lam*p[0] % (2*np.pi); t = (np.arange(K)+.5)*s/K
    G1 = (r0*np.cosh(al*np.cos(t))-1/nn).mean()*s; G2 = (r0*np.sinh(al*np.cos(t))).mean()*s
    return X0(p)+(G1*e+G2*N)/lam
def err(lam, rng=np.random.default_rng(0)):
    m = 0
    for p in np.random.default_rng(1).uniform(.2, 1, (12, 3)):
        h = 1e-3/lam
        D = np.array([(Xl(p+h*e, lam)-Xl(p-h*e, lam))/(2*h) for e in np.eye(3)])
        T = frame(p)[0]-np.diag([.25, 0, 0])
        m = max(m, np.abs(D@eta@D.T-T).max())
    return m
e1, e2 = err(50.), err(200.)
print('corrugation metric error, lambda=50,200:', e1, e2, 'ratio', e1/e2)
assert 3 < e1/e2 < 5

# 3. Q[f] = int Hess f (1-|grad f|^2)^(-1/2): nonzero trace, and nonzero trace-free part.
def Q(alpha, amp, m=141):
    x = [np.linspace(-1, 1, m)*s for s in (alpha, 1, 1)]
    G = np.meshgrid(*x, indexing='ij'); r2 = (G[0]/alpha)**2+G[1]**2+G[2]**2
    f = np.where(r2 < 1, (1-np.minimum(r2, 1))**4, 0)*amp
    d = [t[1]-t[0] for t in x]; g = np.gradient(f, *d)
    w = 1/np.sqrt(1-sum(q*q for q in g))
    return np.array([(np.gradient(g[i], d[i], axis=i)*w).sum()*np.prod(d) for i in range(3)])
q1, q3 = Q(1, .2), Q(3, .2)
print('Q radial', q1, ' Q stretched', q3)
assert abs(q1.sum()) > 1e-3 and np.ptp(q1) < 1e-2*abs(q1[0]) and abs(q3[1]-q3[0]) > .2*abs(q3[1])

# 4. Lattice of bumps, density lambda^2, amplitude lambda: H^{j-1} size of (sum - mean) ~ lambda^{j-1/2}.
def noise(lam, j, M=60):
    d = lam**(-2/3); k = np.arange(-M, M+1)
    K2 = sum(np.meshgrid(k**2, k**2, k**2, indexing='ij')).astype(float); K2[M, M, M] = np.inf
    xi2 = K2*(2*np.pi/d)**2
    c = np.exp(-xi2/(2*lam**2)/4)          # transform of a unit-mass profile of width 1/lambda
    return np.sqrt((c**2*xi2**(j-1))[np.isfinite(K2)].sum())
for j in (0., .25, .4):
    s = log(noise(6e4, j)/noise(6e3, j))/log(10)
    print('j=%.2f slope %.3f  bound j-1/2=%.3f' % (j, s, j-.5)); assert s < j-.5+.05

# 5. Exponents: energy of a unit-mass body on the emitter over scale grows at 2-k = twice the H^1 rate 1-k/2;
#    the rate 1-(j-1/2)k vanishes at j_c = (nu-1)/(nu-2), nu = 4/(2-k).
for k in (1e-3, .3, .7):
    nu = 4/(2-k); jc = (nu-1)/(nu-2)
    assert abs(jc-(.5+1/k)) < 1e-9*jc and abs(2*(1-k/2)-(2-k)) < 1e-14
print('j_c for kappa_*=1.05e-3:', .5+1/1.05e-3); print('all checks pass')
