"""Test A: lambda^2 coefficient of rectangle holonomy = -+ R(d_v, r X) in the frame F, random metric, r down to 1e-6.
Index order (u, v, th1, th2). G = Gram matrix in F = (d_u, d_v/r, d_1, d_2), G has O(1) ordinary jets."""
import numpy as np
from scipy.integrate import solve_ivp
rng = np.random.default_rng(1)
G0 = np.array([[.3, -1, .1, .2], [-1, 0.1, .05, -.1], [.1, .05, 1.2, .1], [.2, -.1, .1, .9]])
n = 6
Am = rng.normal(size=(n, 4, 4)) * .05; Am = Am + Am.transpose(0, 2, 1)
k = rng.normal(size=(n, 4)) * 1.5; ph = rng.uniform(0, 6, n)
def jets(x):
    a = k @ x + ph
    return (G0 + np.einsum('n,nij', np.sin(a), Am), np.einsum('n,na,nij->aij', np.cos(a), k, Am),
            -np.einsum('n,na,nb,nij->abij', np.sin(a), k, k, Am))
def riem(x, r):
    G, d, dd = jets(x); s = np.array([1, r, 1, 1.]); S = np.outer(s, s)   # d_v = r F1
    g, d, dd = G * S, d * S, dd * S
    gi = np.linalg.inv(g)
    low = .5 * (d.transpose(1, 0, 2) + d.transpose(1, 2, 0) - d)           # low[h,i,j] = 1/2(d_i g_hj + d_j g_hi - d_h g_ij)
    dlow = .5 * (dd.transpose(0, 2, 1, 3) + dd.transpose(0, 2, 3, 1) - dd)  # dlow[e,h,i,j]
    Ga = np.einsum('kh,hij->kij', gi, low)
    dGa = np.einsum('kh,ehij->ekij', gi, dlow) - np.einsum('kp,epq,qij->ekij', gi, d, Ga)
    # R^d_{c a b}: R(d_a,d_b)d_c, convention [nabla_a,nabla_b]
    return g, (np.einsum('adbc->dcab', dGa) - np.einsum('bdac->dcab', dGa)
               + np.einsum('dae,ebc->dcab', Ga, Ga) - np.einsum('dbe,eac->dcab', Ga, Ga))
def A(x, V, r):   # connection matrix on W = r V^i F_i, formula of Step 5
    G, d, _ = jets(x); rF = np.array([r, 1, r, r])[:, None, None] * d
    t = np.einsum('i,ijh->hj', V, rF) + np.einsum('jih,i->hj', rF, V) - np.einsum('hij,i->hj', rF, V)
    return .5 * np.linalg.solve(G, t)
def hol(x, X, lam, r):
    P = np.eye(4); pos = x.copy(); ev = np.array([0, 1., 0, 0])
    for V in (ev, X, -ev, -X):
        step = lam * V * np.array([r, 1, r, r])
        f = lambda s, p: (-lam * A(pos + s * step, V, r) @ p.reshape(4, 4)).ravel()
        P = solve_ivp(f, (0, 1), P.ravel(), method='DOP853', rtol=1e-13, atol=1e-15).y[:, -1].reshape(4, 4)
        pos = pos + step
    assert np.allclose(pos, x)
    return P
if __name__ == '__main__':
    N = 6   # expected interpolation error: O(l^(N-2)) = O(l^4), i.e. a factor 16 per halving of l
    W = np.linalg.inv(np.array([[float(j) ** m for m in range(N)] for j in range(N)]))
    for r in (1., .1, 1e-3, 1e-6):
        for X in (np.array([0, 0, 1., 0]), np.array([0, 0, 0, 1.]), np.array([0, 0, 1., 1.])):
            x = rng.uniform(-1, 1, 4); err = []
            g, Rm = riem(x, r); s = np.array([1, r, 1, 1.]); G = jets(x)[0]
            RF = np.einsum('dcab,a,b->dc', Rm, [0, 1., 0, 0], r * X) * s[:, None] / s[None, :]
            D = np.einsum('ed,dcab,a,c,b,e', g, Rm, [0, 1., 0, 0], [0, 1., 0, 0], X, X)
            for l in (.04, .02, .01):
                H = [hol(x, X, j * l, r) - np.eye(4) for j in range(N)]
                C2_ = sum(W[2, j] * H[j] for j in range(N)) / l ** 2
                err.append(np.abs(C2_ + RF).max() / np.abs(RF).max())
            Dh = X @ G @ C2_[:, 1]
            print(f'r={r:5.0e} X={X[2:]} relerr of C2 vs -R(dv,rX), l=.04,.02,.01: {err[0]:.1e} {err[1]:.1e} {err[2]:.1e} (ratios {err[0]/err[1]:.1f}, {err[1]/err[2]:.1f})  g(C2 F1,X)={Dh:+.7f} -D(X,X)={-D:+.7f}')
            assert err[2] < 1e-4 and err[0] / err[2] > 100 and abs(Dh + D) < 1e-4   # order-4 convergence: 256 expected
