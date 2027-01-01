"""Checks for RATE_DICHOTOMY.md. Run: python checks.py  (numpy only, < 1 min)"""
import numpy as np

# 1. Normalization: campaign omega(k) against the source rate 1-(j-1/2)kappa, kappa = 1-kb.
for kb in (1/3, .386, 2/3, .9231, .999):
    k = 1 - kb
    jc = .5 + 1/k
    nu = 4/(2 - k)
    sigma_c = kb/(1 - kb) - .5
    assert abs(jc - (2 + sigma_c)) < 1e-9 and abs(jc - (nu - 1)/(nu - 2)) < 1e-9
    assert abs(jc - 1.5 - kb/(1 - kb)) < 1e-9
    for beta in (0, .3, 1):            # order beta of the first derivative <-> j = 3/2+beta
        assert abs((1 - (1 + beta)*k) - (kb - beta*(1 - kb))) < 1e-12
    print(f"kb={kb:.4f} kappa={k:.4f} j_c={jc:.3f} nu={nu:.4f}  rate at j=3/2: {1-k:+.3f}  j=2: {1-1.5*k:+.3f}")

# 2. Rates in V, Theorem 3.1(ii): 1/2+1/kappa = 0.8 J; and in I: j = 1.12 S, s ~ S.
for J in (2000, 10**4, 10**6):
    k = 1/(.8*J - .5)
    print(f"J={J}: kappa={k:.3e} kb={1-k:.7f} j_c={.5+1/k:.1f} rate(J)={1-(J-.5)*k:+.4f} rate(2)={1-1.5*k:+.5f}")
S = 1e4; print("I: rate at j=1.12S:", round(1 - (1.12*S - .5)/(S - .5), 4))

# 3. Generator of the past cone in vacuum: Y_tt+Y_t = -k(t)Y, k = diag(a,-a)(t), t = -log(affine distance).
def exponents(k, period, n=4000):      # Y ~ e^{-mt}; returns both m
    h = period/n; M = np.eye(2)
    A = lambda t: np.array([[0., 1.], [-k(t), -1.]])
    for i in range(n):
        t = i*h
        k1 = A(t)@M; k2 = A(t+h/2)@(M+h/2*k1); k3 = A(t+h/2)@(M+h/2*k2); k4 = A(t+h)@(M+h*k3)
        M = M + h/6*(k1+2*k2+2*k3+k4)
    return np.sort(-np.log(np.abs(np.linalg.eigvals(M)))/period)

print("constant shear: sum m(1-m) over the two components, area rate (bound 3-2sqrt2 = 0.1716)")
for a in (.05, .15, .2, .25):
    m1 = exponents(lambda t: a, 1.)[1]; m2 = exponents(lambda t: -a, 1.)[1]
    m = (m1 + m2)/2
    assert abs(m1*(1-m1) + m2*(1-m2)) < 1e-6 and (1-m)/m < 3 - 2*2**.5 + 1e-3
    print(f"  a={a}: m=({m1:.4f},{m2:.4f}) area rate={(1-m)/m:+.4f}")
print("oscillating shear k = b W cos(Wt), W = 200: m = 1/2+sqrt(1/4-b^2/2) in both components")
W = 200.
for b in (.3, .5, .65, .70):
    per = 2*np.pi/W
    m1 = exponents(lambda t: b*W*np.cos(W*t), per)[1]; m2 = exponents(lambda t: -b*W*np.cos(W*t), per)[1]
    avg = .5 + np.sqrt(.25 - b*b/2)
    assert abs(m1 - avg) < .02 and abs(m2 - avg) < .02
    m = (m1 + m2)/2
    print(f"  b={b}: m=({m1:.4f},{m2:.4f}) averaged {avg:.4f}  area rate={(1-m)/m:.4f}  kappa=2-1/m={2-1/m:.4f}")

# 4. Transport model w(t,x) = e^t w0(e^{-kappa t}x): H^j seminorm rate 1-(j-1/2)kappa.
kap = .4; x = np.linspace(-400, 400, 2**14); q = 2*np.pi*np.fft.fftfreq(x.size, x[1]-x[0])
semi = lambda w, j: np.sqrt(np.sum(np.abs(q)**(2*j)*np.abs(np.fft.fft(w))**2))
w0 = lambda y: np.exp(-y**2)*np.cos(3*y)
for j in (1, 2, 3, 4):
    r = np.log(semi(np.exp(4.)*w0(np.exp(-kap*4)*x), j)/semi(w0(x), j))/4
    assert abs(r - (1 - (j-.5)*kap)) < 1e-6
    print(f"transport model kappa={kap} j={j}: rate {r:+.4f}")

# 5. Shift of the tip (rate 1) plus physical part with rates < 1: every direction tends to the shift.
rng = np.random.default_rng(0); n = 6
B = rng.normal(size=(n, n)); B *= np.exp(-.3)/np.max(np.abs(np.linalg.eigvals(B)))
U = np.zeros((n+1, n+1)); U[0, 0] = np.e; U[0, 1:] = rng.normal(size=n); U[1:, 1:] = B
D = rng.normal(size=(n+1, 500))
for _ in range(60): D = U@D; D /= np.linalg.norm(D, axis=0)
print("largest angle to the shift after 60 steps:", float(np.max(np.sqrt(np.maximum(0, 1 - D[0]**2)))))
assert np.all(np.abs(np.abs(D[0]) - 1) < 1e-10)
print("all checks passed")
