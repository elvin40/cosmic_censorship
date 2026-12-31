"""Checks for HIGHER_SPIN.md. Run: ../.venv/bin/python checks.py"""
import sympy as sp
from math import ceil

# 1. Length weights. sigma:1, d_u:-1, Psi_i^0 (= Q_{2-i}): 3-i, Psi_0^n: n+3. RHS of d_u Psi_0^n must have weight n+2.
P = lambda i, n=0: 3-i+n
S, N = 1, 0
rhs2 = [P(0,1), S+P(0), P(0)+P(2), 2*P(1), 2*S+P(1), S+P(0), N+S+P(0)]   # 2403.05195, eq. for Psi_0^2
rhs3 = [P(0,2), P(1)+P(0), P(0,1)+P(2), 3*S+P(1), S+2*P(1), S+N+P(0,1), S+P(0,1), 2*S+P(0)]  # Psi_0^3
assert set(rhs2) == {4} and set(rhs3) == {5}
print("1. weights of the exact equations for Psi_0^2, Psi_0^3: homogeneous (4 and 5)")

# 2. Nonlinear tower on a flat screen (eth -> d/dz), C = A0 + t^g A1, t = u_O - u, g generic.
# A function is {(m,k): poly in z,w}, exponent of t = m + k g.
z, w = sp.symbols('z w')
add = lambda a, b: {e: q for e in set(a)|set(b) if (q := sp.expand(a.get(e,0)+b.get(e,0))) != 0}
def mul(a, b, c=1):
    r = {}
    for e, p in a.items():
        for f, q in b.items(): r = add(r, {(e[0]+f[0], e[1]+f[1]): c*p*q})
    return r
D = lambda a: {e: q for e, p in a.items() if (q := sp.diff(p, z)) != 0}
g = sp.symbols('g')
ex = lambda e: e[0]+e[1]*g
du = lambda a: {(e[0]-1, e[1]): sp.expand(-ex(e)*p) for e, p in a.items() if e != (0,0)}
def integ(a, K):   # primitive in u with constant K (value at u_O of a finite charge)
    assert all(e != (-1,0) for e in a)
    r = {(e[0]+1, e[1]): sp.together(-p/(ex(e)+1)) for e, p in a.items()}
    return add(r, {(0,0): K}) if K != 0 else r
def run(A0, A1, K, smax=6):
    C = {(0,0): A0, (0,1): A1}; C = {e:p for e,p in C.items() if p != 0}
    sw = lambda p: p.subs({z: w, w: z}, simultaneous=True)
    Cb = {e: sp.expand(sw(p)) for e, p in C.items()}
    N = du(Cb); Q = {-2: {e: p/2 for e,p in du(N).items()}, -1: {e: p/2 for e,p in D(N).items()}}
    out = []
    for s in range(0, smax+1):
        Q[s] = integ(add(D(Q[s-1]), mul(C, Q[s-2], sp.Rational(s+1, 2))), K)
        sing = [e for e in Q[s] if e[1] > 0]
        out.append(sing)
    return out
gam = sp.Rational(3,4)+sp.Rational(1,1000)
f = lambda e: e[0]+e[1]*gam
r = run(z**9*w**8+1, z**8*w**9+z*w, 1+z**9*w**9)
for s, sing in enumerate(r):
    lo = min(sing, key=f); assert lo == (min(ceil(s/2)-1, 1), 1), (s, lo)
print("2. C(u_O) != 0: lowest singular exponent of Q_s is gamma-1, gamma, gamma, gamma+1, gamma+1, ... for s = 0,1,2,3,4,... (to s=6)")
r = run(sp.Integer(0), z**8*w**9+z*w, sp.Integer(0))
for s, sing in enumerate(r):
    k1 = min((e for e in sing if e[1]==1), key=f); k2 = min((e for e in sing if e[1]==2), key=f)
    assert k1 == (s,1) and k2 == (s-1,2), (s, k1, k2)
print("   C(u_O) = 0 = Q_s(u_O): linear part gamma+s, quadratic part 2*gamma+s-1")

# 3. Spherical tower: 2 psi_ur = r^-1 d_r(r^2 gb F_r) - g W'(F)/r, F = psi/r, (log g)_r = al r F_r^2, (r gb)_r = g(1-2 al W)
al, M, x = sp.symbols('alpha M x'); p = sp.symbols('p0:7'); n = 6   # x = 1/r
def tower(W, sigma):
    psi = sum(p[k]*x**k for k in range(n+1)); F = sp.expand(psi*x)
    dr = lambda f: sp.expand(-x**2*sp.diff(f, x))
    tr = lambda f: sp.series(sp.expand(f), x, 0, n+2).removeO()
    Fr = dr(F); lg = sp.integrate(sp.expand(-al*Fr**2/x**3), x)       # g -> 1 at infinity
    G = tr(sum(lg**k/sp.factorial(k) for k in range(4)))
    y = sp.symbols('y'); Ws = sp.series(W(y), y, 0, 9).removeO()
    WF, W1 = tr(Ws.subs(y, F)), tr(sp.diff(Ws, y).subs(y, F))
    h = sp.expand(G*(1-2*al*WF) - 1)                                    # (r gb)_r - 1 = O(x^2)
    rgb = 1/x - 2*M + sp.integrate(sp.expand(-h/x**2), x)
    rhs = sp.expand(x*dr(sp.expand(rgb*Fr/x)) - G*W1*x)
    # lhs: 2 psi_ur = -2 sum k p_k' x^{k+1}
    return [sp.factor(sp.expand(rhs).coeff(x, k+1)/(-2*k)) for k in range(1, 5)]
for name, W, s in (("scalar", lambda y: 0*y, 0), ("sigma", lambda y: sp.sin(y)**2, 1)):
    t = tower(W, s)
    # al has weight 0; weight of p_k is k+1 if p0 (weight 1, F dimensionless); M weight 1
    wt = {p[k]: k+1 for k in range(7)}; wt[M] = 1; wt[al] = 0
    for k, e in enumerate(t, 1):
        assert e.free_symbols <= set(p[:k])|{M, al}, "triangular"
        if e != 0:
            q = sp.Poly(e, *p, M, al)
            assert {sum(a*wt[v] for a, v in zip(m, q.gens)) for m in q.monoms()} == {k}
        if k <= 3: print("3.", name, f"d_u psi_{k} =", e)

# 4. eth^{s+2} on spin weight -s, l >= s: no kernel for s >= 2; kernel l = 0,1 (s=0), l = 1 (s=1)
for s in range(0, 9):
    ker = [l for l in range(s, 40) if any((l-q)*(l+q+1) == 0 for q in range(-s, 2))]
    assert ker == ([0,1] if s == 0 else [1] if s == 1 else [])
print("4. linear flux of Q_s(T) vanishes only for s=0 (l=0,1), s=1 (l=1)")

# 5. Linear recurrence of Psi_0^(n) (2112.15573): factor ((l-2)(l+3)-n(n+5))/(2(n+1)); zero exactly at n = l-2
for l in range(2, 30):
    assert [k for k in range(60) if (l-2)*(l+3)-k*(k+5) == 0] == [l-2]
print("5. conserved quantity at n = l-2; ratio of successive terms ~ l^2 t/(2 (n+1)^2 r) for l >> n")

# 6. Drift on H: e1+e2 = e1^2+e2^2 ; J = (1-(1+a)e)/(1-a); J<1 <=> e > a/(1+a)
a, e = sp.symbols('a e')
assert sp.simplify((1-(1-(1+a)*e)/(1-a)) - ((1+a)*e-a)/(1-a)) == 0
assert sp.simplify(((1-(1+a)*1)/(1-a)) - (-a/(1-a))) == 0   # shear-free: e=1, repelling a=-b: b/(1+b) < 1
print("6. angular rate: J < 1 iff e > a/(1+a); shear-free generator J = -a/(1-a) < 1")
