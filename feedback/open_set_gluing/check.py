# Checks of the elementary statements in ../OPEN_SET_GLUING.md (exact rational arithmetic, no input files).
from fractions import Fraction as Fr
import itertools
import random

def convergents(d):                      # p_n/q_n and p_{n-1}/q_{n-1} of [d0;d1,...]
    p, p1, q, q1 = 1, 0, 0, 1
    for a in d: p, p1, q, q1 = a*p+p1, p, a*q+q1, q
    return p, p1, q, q1

def value(d):
    x = Fr(d[-1])
    for a in reversed(d[:-1]): x = a + 1/x
    return x

# Section 4.1: proportion of a cylinder with next digit >= N is (1+t)/(N+t), t = q_{n-1}/q_n.
for d in itertools.product(range(1, 6), repeat=4):
    p, p1, q, q1 = convergents(d); t = Fr(q1, q)
    M = lambda x: (p + x*p1)/(q + x*q1)
    for N in (1, 2, 7, 100):
        r = abs(M(Fr(1, N)) - M(Fr(0)))/abs(M(Fr(1)) - M(Fr(0)))
        assert r == (1+t)/(N+t) and Fr(1, N) <= r <= Fr(2, N+1)

# Section 4.1: height of the vertical geodesic to y in the cusp p/q: 1/(2 q^2 |y-p/q|) = (Y_{n+1}+t)/2.
random.seed(1)
for _ in range(2000):
    d = [random.randint(1, 9) for _ in range(8)]; n = random.randint(1, 6)
    p, p1, q, q1 = convergents(d[:n]); y = value(d)
    assert 1/(2*q*q*abs(y-Fr(p, q))) == (value(d[n:]) + Fr(q1, q))/2

# Section 2.3: u = 4-1/N has moderate V, and V is >= N two transitions later.
F = lambda u: u-1 if u > 2 else 1/(u-1)
V = lambda u: 2+u+1/(u-1)+1/abs(u-2)
for N in (10**3, 10**6):
    u = 4-Fr(1, N); assert V(u) < 7 and V(F(F(u))) >= N

# Section 5.2: rates G = k - tr k and twist rates 2k_i for the incident state K(1,1) and after the transition.
G = lambda k: [x-sum(k) for x in k]
k0 = [1, -2, -2]; k1 = [k0[0]-2, k0[1]+2, k0[2]+2]     # S1 of (3.4), v1 = 1
assert G(k0) == [4, 1, 1] and k1 == [-1, 0, 0] and G(k1) == [0, 1, 1]
a, T = Fr(1), Fr(1, 2)                                 # exponents in units of a; T = a/2
grad = a + G(k0)[0]*T                                  # optical gradient of the shear, new long direction
h = grad/3; assert h == 1                              # gradient h^3 = e^{-3a}, so h = e^{-a}
cost = [2*a + x*T + 4*(T-x*T) for x in [Fr(i, 10) for i in range(11)]]   # source e^{-2a-s} at time s = xT, then rate -4
assert min(cost) == Fr(5, 2)                           # new twist about e^{-5a/2}; (24.1) needs h^{3/2} = e^{-3a/2}
print("all checks passed")
