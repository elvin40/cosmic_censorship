"""profiles on the past cone from snapshots of one run"""
from fam import *
from numpy.polynomial import legendre as L
def fields(h, lp, n):
    X, D, S, Q, A, B, M, Vi, w = getops(n); ne = len(h); dx = .5**lp[0]; xl = lp[1]*dx; z = [np.zeros((ne, n)) for _ in range(4)]
    rhs(h, xl, dx, ne, n, X, D, S, Q, w, *z); return xl, dx, z[2], z[3]                    # g, gb
def ev(F, xl, dx, Vi, x):
    e = np.clip(np.searchsorted(xl, x, side='right')-1, 0, len(xl)-1); s = 2*(x-xl[e])/dx[e]-1
    return np.einsum('ij,ij->i', L.legvander(s, F.shape[1]-1), (F@Vi.T)[e])
def profiles(go, us, T0, T1, dT=.02, x=np.linspace(0, 1.5, 61), rho=.45, per=None):
    """go(usnap) -> run tuple.  returns T, t = -log r_C, h(T,x), mu(T,x) with x = r/r_C"""
    T = np.arange(T0, T1, dT); o = go(us-np.exp(-T)); n = o[4].shape[1]; Vi = getops(n)[7]; K = len(o[6]); T = T[:K]; F = []
    ua = np.array([s[0] for s in o[8]]); Ra = np.array([s[1] for s in o[8]]); T = -np.log(us-ua)
    for h, lp in zip(o[6], o[7]): F.append(fields(h, lp, n))
    V = lambda k, r: -ev(F[k][3], F[k][0], F[k][1], Vi, np.array([min(r/Ra[k], 1.)]))[0]/2
    r = np.empty(K)
    for it in range(12 if per else 1):                          # start radius: rho(T_end) = rho(T_end - per), found by iteration
        r[-1] = rho*(us-ua[-1])
        for k in range(K-2, -1, -1):                                # trapezoid backwards along the ingoing ray
            du = ua[k]-ua[k+1]; v = V(k+1, r[k+1]); y = r[k+1]+du*v
            for _ in range(4): y = r[k+1]+du/2*(v+V(k, y))
            r[k] = y

        if per: rho = np.interp(T[-1]-per, T, r/(us-ua))
    H = np.array([ev(o[6][k], F[k][0], F[k][1], Vi, np.minimum(x*r[k]/Ra[k], 1.)) for k in range(K)])
    M = np.array([1-ev(F[k][3], F[k][0], F[k][1], Vi, np.minimum(x*r[k]/Ra[k], 1.))/ev(F[k][2], F[k][0], F[k][1], Vi, np.minimum(x*r[k]/Ra[k], 1.)) for k in range(K)])
    return T, -np.log(r), H, M, o
def match(T, H, lo, w, Hs):
    """sign-reversed repetition: rms over 0<=x<=1 of h(T+S)+h(T)-const for T in [lo,lo+w]"""
    b = []
    m = (T >= lo) & (T <= lo+w)
    for S in Hs:
        G = np.array([np.interp(T[m]+S, T, H[:, k]) for k in range(H.shape[1])]).T+H[m]; b.append((np.sqrt(((G-G.mean())**2).mean()), S, G.mean()))
    return min(b), np.sqrt(((H[m]-H[m].mean())**2).mean())
if __name__ == '__main__':                                      # control on the known solution, single shell
    A = .18135946875236; go = lambda us: run(gauss(A, 2., .5), 5., usnap=us, **MID)
    lo, hi, ol, oh = bisect(lambda a: run(gauss(a, 2., .5), 5., **MID), A-1e-9, A+1e-9); E = extrema(ol[3][:, 0], ol[3][:, 1]); us = ustar(E[3:6, 0])
    T, t, H, M, o = profiles(lambda s: run(gauss(lo, 2., .5), 5., usnap=s, **MID), us, 2., 9.5, per=1.7227); print('known us', us, 'T', T[0], T[-1], len(T))
    print('sign-reversed repetition', match(T, H[:, :41], 3.5, 2.5, np.arange(1.5, 2, .002)))
    k = (T > 4) & (T < 4+3.4455); a = M[:, 40]/(1-M[:, 40]); print('mean a on C over a period (mean over t)', np.trapezoid(a[k], t[k])/(t[k][-1]-t[k][0]), 'max mu inside', M[k][:, :41].max(), 'dt/dT', (t[k][-1]-t[k][0])/(T[k][-1]-T[k][0]))
    np.savez('known.npz', T=T, t=t, H=H, M=M)
