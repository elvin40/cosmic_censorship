"""Check of Lemma 1 (tetrad E). Part 1: exact Kerr, outgoing PG coordinates (u,r,theta,phi).
Part 2: a non-vacuum metric with an outgoing PG structure and radiation-type deviations.
Printed: r^2 * max|omega_E| (Kerr), r * max|omega_E - decay part| (radiating), and for contrast the
largest first derivative of the metric in the coordinates (u+r, r N) (radiating)."""
from mpmath import mp, mpf, matrix, sin, cos, sqrt, diff, eye
import mpmath as M
mp.dps = 40
h = mpf(10)**(-14)

def kerr(a, m):
    def g(x):
        u, r, t, p = x
        q2 = r*r + a*a*cos(t)**2; s2 = sin(t)**2; D = r*r + a*a - 2*m*r
        S2 = (r*r + a*a)*q2 + 2*m*r*a*a*s2
        G = matrix(4, 4)
        G[0,0] = -(1 - 2*m*r/q2); G[0,1] = G[1,0] = -1; G[1,3] = G[3,1] = a*s2
        G[0,3] = G[3,0] = -2*m*r*a*s2/q2; G[2,2] = q2; G[3,3] = S2*s2/q2
        return G
    def e3(x):
        u, r, t, p = x; q2 = r*r + a*a*cos(t)**2
        return [2*(r*r + a*a)/q2, -(r*r + a*a - 2*m*r)/q2, 0, 2*a/q2]
    return g, e3

def rad(eps):
    # g = -V du^2 - 2 du dr + r^2 h_AB (dx^A - U^A du)(dx^B - U^B du); d_r is geodesic, r affine
    def parts(x):
        u, r, t, p = x
        w = eps*cos(u)
        c1 = w*sin(t)**2*cos(2*p)/r; c2 = w*sin(t)**2*sin(p)*cos(t)/r
        h = matrix([[1 + c1, c2*sin(t)], [c2*sin(t), (1 - c1)*sin(t)**2]])
        V = 1 + w*(1 + sin(t)*cos(p)) - mpf(2)/r
        U = [eps*sin(u)*sin(t)*cos(p)*cos(t)/r, -eps*cos(u)*sin(p)/r]      # r U ~ 1: e_3(J) = O(1/r)
        return V, U, h
    def g(x):
        u, r, t, p = x; V, U, hh = parts(x); G = matrix(4, 4)
        G[0,1] = G[1,0] = -1; G[0,0] = -V
        for A in range(2):
            for B in range(2):
                G[2+A,2+B] = r*r*hh[A,B]
                G[0,0] += r*r*hh[A,B]*U[A]*U[B]
                G[0,2+A] -= r*r*hh[A,B]*U[B]; G[2+A,0] -= r*r*hh[A,B]*U[B]
        return G
    def e3(x):
        V, U, hh = parts(x)
        return [mpf(2), -V, 2*U[0], 2*U[1]]
    return g, e3

def N(x):
    t, p = x[2], x[3]
    return [sin(t)*cos(p), sin(t)*sin(p), cos(t)]
def dN(x):
    t, p = x[2], x[3]
    return [[0, 0, cos(t)*cos(p), -sin(t)*sin(p)], [0, 0, cos(t)*sin(p), sin(t)*cos(p)], [0, 0, -sin(t), 0]]

def ip(G, X, Y): return sum(G[i,j]*X[i]*Y[j] for i in range(4) for j in range(4))

def tetrad(g, e3f, x):
    G = g(x); Gi = G**-1; e4 = [0, 1, 0, 0]; e3 = e3f(x); r = x[1]
    assert abs(ip(G, e3, e3)) < 1e-25 and abs(ip(G, e3, e4) + 2) < 1e-25
    n = [(e4[i] - e3[i])/2 for i in range(4)]; e0 = [(e4[i] + e3[i])/2 for i in range(4)]
    Nn, d = N(x), dN(x); T = []
    for i in range(3):
        gr = [sum(Gi[k,j]*d[i][j] for j in range(4)) for k in range(4)]
        a4, a3 = ip(G, gr, e4), ip(G, gr, e3)
        hor = [gr[k] + (a4*e3[k] + a3*e4[k])/2 for k in range(4)]
        T.append([Nn[i]*n[k] + r*hor[k] for k in range(4)])
    P = matrix(3, 3)
    for i in range(3):
        for j in range(3): P[i,j] = ip(G, T[i], T[j])
    w, Q = M.eigsy(P); H = Q*M.diag([1/sqrt(w[i]) for i in range(3)])*Q.T
    return [e0] + [[sum(H[i,j]*T[j][k] for j in range(3)) for k in range(4)] for i in range(3)]

def omega(g, e3f, x):
    E = tetrad(g, e3f, x); G = g(x); eta = [-1, 1, 1, 1]
    dE = []
    for k in range(4):
        xp, xm = list(x), list(x); xp[k] += h; xm[k] -= h
        A, B = tetrad(g, e3f, xp), tetrad(g, e3f, xm)
        dE.append([[(A[a][i] - B[a][i])/(2*h) for i in range(4)] for a in range(4)])
    c = [[[0]*4 for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(4):
            br = [sum(E[a][k]*dE[k][b][i] - E[b][k]*dE[k][a][i] for k in range(4)) for i in range(4)]
            for d in range(4): c[a][b][d] = ip(G, br, E[d])
    return max(abs(c[a][b][d] - c[b][d][a] + c[d][a][b])/2 for a in range(4) for b in range(4) for d in range(4))

def cart(g, x):
    # metric components in (T,y) = (u+r, rN), first derivatives by differences in those directions
    def comp(x):
        u, r, t, p = x; J = matrix(4, 4); n, d = N(x), dN(x)
        J[0,0] = J[0,1] = 1
        for i in range(3):
            J[1+i,1] = n[i]; J[1+i,2] = r*d[i][2]; J[1+i,3] = r*d[i][3]
        K = J**-1
        return K.T*g(x)*K, K
    _, K = comp(x); m = 0
    D = []
    for k in range(4):
        xp, xm = list(x), list(x); xp[k] += h; xm[k] -= h
        D.append((comp(xp)[0] - comp(xm)[0])/(2*h))
    for mu in range(4):
        for i in range(4):
            for j in range(4): m = max(m, abs(sum(K[k,mu]*D[k][i,j] for k in range(4))))
    return m

pt = lambda r, th: [mpf('0.7'), mpf(r), mpf(th), mpf('0.9')]
print("Kerr a=0.9 m=1:  r, theta, r^2*max|omega_E|")
g, e3 = kerr(mpf('0.9'), mpf(1)); K = []
for th in ('0.05', '1.1', '2.6'):
    for r in (20, 200, 2000):
        v = r*r*omega(g, e3, pt(r, th)); K.append(v); print("  ", r, th, M.nstr(v, 8))
assert max(K) < 10
print("radiating test metric eps=0.05:  r, r*max|omega_E|, r*max|d g_cart|")
g, e3 = rad(mpf('0.05')); R = []
for r in (50, 500, 5000):
    v, c = r*omega(g, e3, pt(r, '1.1')), r*cart(g, pt(r, '1.1')); R.append(v)
    print("  ", r, M.nstr(v, 8), M.nstr(c, 8))
assert max(R)/min(R) < 2
