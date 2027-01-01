"""Checks for RESTRICTED_SCC_2.md (sympy and numpy, floating point parts without error bounds)."""
import sympy as sp, numpy as np

def riemann(g, x):
    n = len(x); gi = g.inv().applyfunc(sp.simplify)
    G = [[[sp.expand(sum(gi[a, d]*(sp.diff(g[d, b], x[c])+sp.diff(g[d, c], x[b])-sp.diff(g[b, c], x[d]))
          for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
    R = lambda a, b, c, d: (sp.diff(G[a][b][d], x[c])-sp.diff(G[a][b][c], x[d])
          + sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in range(n)))
    return gi, G, [[[[R(a, b, c, d) for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]

def box(u, g, gi, x):
    d = sp.sqrt(-g.det())
    return sp.simplify(sum(sp.diff(d*gi[a, b]*sp.diff(u, x[b]), x[a]) for a in range(len(x)) for b in range(len(x)))/d)

# Part 1: plane-wave quotient  dx^2+dy^2-2 dz dT+(f-T)dz^2, z periodic.
T, z, x, y = X = sp.symbols('T z x y', real=True)
bx, by = sp.symbols('b_x b_y', real=True)
f = (2*bx**2+bx)*x**2/2+(2*by**2+by)*y**2/2            # A = 2 B^2 + B
h = (bx*x**2+by*y**2)/2; s = h-T; b = bx+by
g = sp.Matrix([[0, -1, 0, 0], [-1, f-T, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
gi, G, R = riemann(g, X)
Ric = sp.Matrix(4, 4, lambda i, j: sp.simplify(sum(R[a][i][a][j] for a in range(4))))
trA = 2*bx**2+bx+2*by**2+by
assert all(sp.simplify(Ric[i, j]) == 0 for i in range(4) for j in range(4) if (i, j) != (1, 1))
assert sp.simplify(Ric[1, 1]+trA/2) == 0               # vacuum iff tr A = 0
low = lambda a, b_, c, d: sum(g[a, e]*R[e][b_][c][d] for e in range(4))
print("plane wave: nonzero R_abcd:", {(a, b_, c, d): sp.factor(low(a, b_, c, d)) for a in range(4) for b_ in range(a+1, 4)
      for c in range(4) for d in range(c+1, 4) if sp.simplify(low(a, b_, c, d)) != 0})
ds = sp.Matrix([sp.diff(s, v) for v in X])
assert sp.simplify((ds.T*gi*ds)[0]+s) == 0             # |d s|^2 = -s: s is a time function for s > 0, null at s = 0
assert sp.simplify(box(s, g, gi, X)-(b-1)) == 0        # so box s^p = p(b-p)s^(p-1), and s^b is harmonic
S = sp.symbols('S', positive=True); p = sp.symbols('p')
assert sp.simplify(p*S**(p-1)*(b-1)+p*(p-1)*S**(p-2)*(-S)-p*(b-p)*S**(p-1)) == 0
assert sp.expand(f-h-(bx**2*x**2+by**2*y**2)) == 0    # z-circles are spacelike for s > 0
a = 0.1; r = lambda a: (-1+np.sqrt(1+8*a))/4
print(f"a=0.1: b_x={r(a):.4f}, b_y={r(-a):.4f}, b={r(a)+r(-a):.4f} (negative), 1/(2|b_y|)={1/(2*abs(r(-a))):.3f}")

# Part 2: Kretschmann scalar of polarized Gowdy metrics on vertical lines.
t, th, xx, yy = Y = sp.symbols('t theta x y', positive=True)
def kretsch(U, A, Rr):
    L = sp.exp(2*A-2*U); g = sp.diag(-L, L, sp.exp(2*U), Rr**2*sp.exp(-2*U))
    gi, G, R = riemann(g, Y)
    return sum(gi[b_, b_]*gi[c, c]*gi[d, d]*g[a, a]*R[a][b_][c][d]**2 for a in range(4) for b_ in range(4) for c in range(4) for d in range(4))
def asym(pf, name, c0):
    """T^3 form R=t: U = p ln t + m + t^2 (...), A from the constraints; c0 = p(theta=0)."""
    l = sp.log(t); m = 0
    u2 = pf.diff(th, 2)*(l-1)/4                                  # U_tt+U_t/t = U_thth to this order
    U = pf*l+t**2*u2
    At = lambda U: t*(sp.diff(U, t)**2+sp.diff(U, th)**2); Ath = lambda U: 2*t*sp.diff(U, t)*sp.diff(U, th)
    K = kretsch(U, sp.Function('A')(t, th), t)
    A = sp.Function('A')(t, th)
    for d in [(t, 2), (th, 2)]: K = K.subs(sp.diff(A, d), sp.diff(At(U) if d[0] == t else Ath(U), d[0]))
    K = K.subs(sp.diff(A, t, th), sp.diff(At(U), th)).subs(sp.diff(A, t), At(U)).subs(sp.diff(A, th), Ath(U))
    K = K.subs(A, U.subs(th, 0)).subs(th, 0)                     # A = U at theta=0 up to a constant for p in {0,1}: p^2=p
    F = sp.lambdify(t, K, 'mpmath')
    import mpmath as mp; mp.mp.dps = 60
    vals = [(k, F(mp.mpf(10)**-k)) for k in (4, 8, 16, 24)]
    print(name, [f"10^-{k}: {mp.nstr(v, 4)}" for k, v in vals]); return vals
v = asym(1+th, "p=1+theta (simple crossing), K:", 1); print("   K t^2 / ln^2 t:", [float(w*10**(-2*k)/(k*np.log(10))**2) for k, w in v], " K t^2:", [float(w*10**(-2*k)) for k, w in v])
v = asym(1+th**2, "p=1+theta^2 (double), K:", 1); print("   K / ln^2 t:", [float(w/(k*np.log(10))**2) for k, w in v])
v = asym(1+th**3, "p=1+theta^3 (exceptional), K:", 1)
