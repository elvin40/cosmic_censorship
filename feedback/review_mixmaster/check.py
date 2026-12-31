"""Independent checks for REVIEW_MIXMASTER.md. Run: feedback/.venv/bin/python feedback/review_mixmaster/check.py"""
import numpy as np
from scipy.integrate import solve_ivp

# 1. Taub-NUT at the Cauchy horizon: limit state in Wainwright-Hsu type variables.
#    g = -dT^2/U + 4l^2 U w1^2 + (T^2+l^2)(w2^2+w3^2), U = (-T^2+2mT+l^2)/(T^2+l^2)
m, l = 1., .7
U = lambda T: (-T*T+2*m*T+l*l)/(T*T+l*l)
Tm = m-np.hypot(m, l)
print("1. Taub-NUT near the horizon: sum p, exponents, n_i/theta, a_i*theta")
for h in (1e-2, 1e-4, 1e-6):
    T = Tm+h; dU = ((-2*T+2*m)*(T*T+l*l)-(-T*T+2*m*T+l*l)*2*T)/(T*T+l*l)**2; s = np.sqrt(U(T))
    a = np.array([2*l*s, np.hypot(T, l), np.hypot(T, l)])
    H = np.array([dU/(2*s), T*s/(T*T+l*l), T*s/(T*T+l*l)]); th = H.sum()
    n = np.array([a[0]/(a[1]*a[2]), a[1]/(a[2]*a[0]), a[2]/(a[0]*a[1])])/th
    print("   h=%.0e exponents %s  N %s  a*theta %s" % (h, np.round(H/th, 5), np.round(n, 5), np.round(a*th, 4)))
assert n[1] > .1 and n[0] < 1e-3        # N2=N3 has a nonzero limit: not a point of the Kasner circle

# 2. chords of the type II orbits: end points among {T_i, Q_i}
ang = np.array([np.pi, np.pi/3, -np.pi/3]); T = np.c_[np.cos(ang), np.sin(ang)]; S = np.r_[T, -T]
nm = ["T1", "T2", "T3", "Q1", "Q2", "Q3"]; found = []
for i in range(3):
    P = -2*T[i]
    for a_, x in enumerate(S):
        d = x-P; y = P+d*(P@P-1)/(d@d)       # second intersection with the unit circle
        for b_, z in enumerate(S):
            if np.linalg.norm(y-z) < 1e-9 and a_ < b_: found.append((i+1, nm[a_], nm[b_]))
print("2. type II orbits with both ends in {T,Q}:", found); assert found == [(1, 'T1', 'Q1'), (2, 'T2', 'Q2'), (3, 'T3', 'Q3')]

# 3. null case of Step 6: (*) <=> k is a principal null direction. For type I Kasner, scan all
#    unit n for d|_{n^perp} = multiple of 1, and test whether the set is preserved along null geodesics.
def ex(u): return np.array([-u, 1+u, u+u*u])/(1+u+u*u)
def aniso(p, n):
    d = p*(1-p); b = np.linalg.svd(n[None])[2][1:]; M = b@np.diag(d)@b.T
    return np.hypot(M[0, 0]-M[1, 1], 2*M[0, 1])
worst = np.inf
for u in np.linspace(1.05, 12, 60):
    p = ex(u); d = p*(1-p); o = np.argsort(d); a, b, c = o
    n = np.zeros(3); n[a] = np.sqrt(d[b]-d[a]); n[c] = np.sqrt(d[c]-d[b]); n /= np.linalg.norm(n)
    assert aniso(p, n) < 1e-12
    n2 = n*2.**(-p); n2 /= np.linalg.norm(n2); worst = min(worst, aniso(p, n2)/np.ptp(d))
print("3. PND of Kasner found by the formula; after transport from s=1 to s=2 the relative defect is at least %.3g" % worst)
assert worst > 0

# 4. type IX toward the singularity, second initial datum: maxima of a_i, and the ratio a_k*theta (injectivity)
def rhs(h, y):
    A = np.exp(2*y[:3]); return np.r_[y[3:], [.5*((A[(i+1) % 3]-A[(i+2) % 3])**2-A[i]**2) for i in range(3)]]
def con(y):
    A = np.exp(2*y[:3]); v = y[3:]
    return v[0]*v[1]+v[1]*v[2]+v[2]*v[0]-.25*(A@A-2*(A[0]*A[1]+A[1]*A[2]+A[2]*A[0]))
L = np.array([-.4, -.1, -.6]); v = np.array([.5, .8, 0.]); v[2] = (-con(np.r_[L, 0, 0, 0])-v[0]*v[1])/(v[0]+v[1])
y0 = np.r_[L, v]
s = solve_ivp(rhs, (0, -2e4), y0, method='DOP853', rtol=1e-11, atol=1e-12)
V = s.y[:3].sum(0); th = s.y[3:].sum(0)*np.exp(-V)
print("4. constraint/L^2 %.1e; ln t-scale: %.1f -> %.1f" % (abs(con(s.y[:, -1]))/s.y[3:, -1].sum()**2, -np.log(th[0]), -np.log(th[-1])))
mx = np.exp(np.maximum.accumulate(s.y[:3].max(0)[::-1])[::-1])       # sup of all a_i from now to the singularity
at = (s.y[:3].min(0)+np.log(th))                                    # ln min a_k*theta
for f in (0, .25, .5, .75, .9): j = int(f*(s.t.size-1)); print("   ln theta %8.1f  sup later max a_i %.3g   ln(min a_k theta) %.1f" % (np.log(th[j]), mx[j], at[j]))
