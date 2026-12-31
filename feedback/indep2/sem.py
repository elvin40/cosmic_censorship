"""Spectral-element evolution of the spherical Einstein-scalar system (Ric = 2 dphi dphi) on outgoing cones.
Coordinates (u, x): x = r/R(u), R(u) = radius of one ingoing ray. No ray is dropped and no ray label is used.
h = d(r phi)/dr. Elements in x are split or merged by the size of the top Legendre coefficients (split is exact)."""
import numpy as np, numba as nb
from numpy.polynomial import legendre as L

def ops(n):
    """nodes on [-1,1], derivative, integral from -1, average from -1, derivative-free (f-avg)/xi, splits, Legendre transform"""
    p = n-1; P = L.Legendre.basis(p)
    x = np.concatenate([[-1.], np.sort(P.deriv().roots().real), [1.]])
    V = L.legvander(x, p); Vi = np.linalg.inv(V)
    D = np.stack([L.legval(x, L.legder(np.eye(n)[k])) if k else 0*x for k in range(n)], 1) @ Vi
    S = np.stack([L.legval(x, L.legint(np.eye(n)[k], lbnd=-1)) for k in range(n)], 1) @ Vi
    w = 2/(p*n*L.legval(x, np.eye(n)[p])**2)
    s = (x+1)/2                                                  # monomial basis on [0,1] for the innermost element
    Q = np.empty((n, n))                                         # Q f = (f - avg f)/s
    for k in range(n):                                           # s-polynomials: integrate Legendre exactly with Gauss quadrature
        gx, gw = L.leggauss(n+2); f = lambda y: L.legval(y, np.eye(n)[k])
        df = lambda y: L.legval(y, L.legder(np.eye(n)[k])) if k else 0*y
        for i in range(n):                                       # (f - avg)/s = (1/s) int_0^1 (f(s)-f(ts)) dt = 2 int int f'
            tot = 0.
            for t, wt in zip((gx+1)/2, gw/2):                    # f(s)-avg = int_0^s sigma f'(sigma) dsigma / s = s int_0^1 t f'(ts) dt
                tot += wt*t*df(2*t*s[i]-1)*2
            Q[i, k] = tot
    Q = Q @ Vi
    A = L.legvander((x-1)/2, p) @ Vi; B = L.legvander((x+1)/2, p) @ Vi   # left and right halves
    y = x; M = np.empty((n, 2*n))                                # merge: L2 projection from the two halves
    gx, gw = L.leggauss(n+2); G = L.legvander(gx, p); nrm = (2*np.arange(n)+1)/2
    Ml = (G @ Vi); Mc = np.concatenate([(L.legvander((gx-1)/2, p)*gw[:, None]/2*nrm).T @ Ml, (L.legvander((gx+1)/2, p)*gw[:, None]/2*nrm).T @ Ml], 1)
    M = V @ Mc
    return tuple(np.ascontiguousarray(a) for a in (x, D, S, Q, A, B, M, Vi, w))

@nb.njit(cache=True, fastmath=False, error_model='numpy')
def rhs(h, xl, dx, ne, n, X, D, S, Q, w, dh, phi, g, gb):
    """returns gb at x=1, max mu, max speed/dx.  dh = R dh/du at fixed x"""
    I = 0.; Lg = 0.; J = 0.; mm = 0.; q = np.empty(n); qg = np.empty(n)
    for e in range(ne):
        d = dx[e]; hd = d/2
        if e == 0:
            for i in range(n):
                t = 0.
                for j in range(n): t += Q[i, j]*h[0, j]
                q[i] = t/d; phi[0, i] = h[0, i]-t*(X[i]+1)/2
            I = phi[0, n-1]*d
        else:
            for i in range(n):
                t = 0.
                for j in range(n): t += S[i, j]*h[e, j]
                x = xl[e]+hd*(X[i]+1); phi[e, i] = (I+hd*t)/x; q[i] = (h[e, i]-phi[e, i])/x
            I = phi[e, n-1]*(xl[e]+d)
        for i in range(n):
            t = 0.
            for j in range(n): t += S[i, j]*q[j]*q[j]*(xl[e]+hd*(X[j]+1))
            g[e, i] = np.exp(Lg+hd*t)
        Lg = np.log(g[e, n-1])
        if e == 0:
            for i in range(n):
                t = 0.
                for j in range(n): t += Q[i, j]*g[0, j]
                qg[i] = t/d; gb[0, i] = g[0, i]-t*(X[i]+1)/2
            J = gb[0, n-1]*d
        else:
            for i in range(n):
                t = 0.
                for j in range(n): t += S[i, j]*g[e, j]
                x = xl[e]+hd*(X[i]+1); gb[e, i] = (J+hd*t)/x; qg[i] = (g[e, i]-gb[e, i])/x
            J = gb[e, n-1]*(xl[e]+d)
        for i in range(n):
            dh[e, i] = .5*qg[i]*q[i]*(xl[e]+hd*(X[i]+1)); m = 1-gb[e, i]/g[e, i]
            if m > mm or m != m: mm = m
    G = gb[ne-1, n-1]; sp = 0.
    for e in range(ne):
        for i in range(n):
            a = .5*(gb[e, i]-(xl[e]+dx[e]*(X[i]+1)/2)*G); t = 0.
            for j in range(n): t += D[i, j]*h[e, j]
            dh[e, i] += a*t*2/dx[e]; sp = max(sp, abs(a)/dx[e])
        if e < ne-1:
            a = .5*(gb[e, n-1]-(xl[e]+dx[e])*G); jmp = h[e+1, 0]-h[e, n-1]
            if a > 0: dh[e, n-1] += a*jmp*2/(w[n-1]*dx[e])
        if e > 0:
            a = .5*(gb[e, 0]-xl[e]*G)
            if a < 0: dh[e, 0] += a*(h[e, 0]-h[e-1, n-1])*2/(w[0]*dx[e])
    return G, mm, sp

@nb.njit(cache=True, error_model='numpy')
def regrid(h, lev, pos, ne, n, A, B, M, Vi, tol, NE):
    """binary tree of elements: element = [pos, pos+1] 2^-lev"""
    h2 = np.empty_like(h); l2 = np.empty_like(lev); p2 = np.empty_like(pos); k = 0; e = 0; ch = False
    while e < ne:
        a1 = 0.; a2 = 0.
        for j in range(n): a1 += Vi[n-1, j]*h[e, j]; a2 += Vi[n-2, j]*h[e, j]
        if abs(a1)+abs(a2) > tol and lev[e] < 60 and k+ne-e+2 < NE:
            for i in range(n):
                s = 0.; t = 0.
                for j in range(n): s += A[i, j]*h[e, j]; t += B[i, j]*h[e, j]
                h2[k, i] = s; h2[k+1, i] = t
            l2[k] = l2[k+1] = lev[e]+1; p2[k] = 2*pos[e]; p2[k+1] = 2*pos[e]+1; k += 2; e += 1; ch = True; continue
        if e+1 < ne and lev[e] == lev[e+1] and lev[e] > 0 and pos[e] % 2 == 0 and pos[e+1] == pos[e]+1:
            c1 = 0.; c2 = 0.; err = 0.
            for i in range(n):
                s = 0.
                for j in range(n): s += M[i, j]*h[e, j]+M[i, n+j]*h[e+1, j]
                h2[k, i] = s
            for j in range(n): c1 += Vi[n-1, j]*h2[k, j]; c2 += Vi[n-2, j]*h2[k, j]
            for i in range(n):
                s = 0.; t = 0.
                for j in range(n): s += A[i, j]*h2[k, j]; t += B[i, j]*h2[k, j]
                err = max(err, abs(s-h[e, i]), abs(t-h[e+1, i]))
            if err < .02*tol and abs(c1)+abs(c2) < .1*tol:
                l2[k] = lev[e]-1; p2[k] = pos[e]//2; k += 1; e += 2; ch = True; continue
        for i in range(n): h2[k, i] = h[e, i]
        l2[k] = lev[e]; p2[k] = pos[e]; k += 1; e += 1
    return h2, l2, p2, k, ch

@nb.njit(cache=True, error_model='numpy')
def evolve(h0, lev0, pos0, R0, u0, O, tol, cfl, mth, umax, mdis, NT, usnap, every):
    """code 1: mu > mth.  code 0: all rays reached the center (R small) or mu stays small.  history H = (u, phi_c, max mu, R, dphi_c/du, x of max mu)
    mdis: after max mu has been > .3, the first time max mu < mdis ends the run (0 = never)"""
    X, D, S, Q, A, B, M, Vi, w = O; n = len(X); NE = 160
    h = np.zeros((NE, n)); lev = np.zeros(NE, np.int64); pos = np.zeros(NE, np.int64); ne = len(lev0)
    h[:ne] = h0; lev[:ne] = lev0; pos[:ne] = pos0
    k1 = np.zeros((NE, n)); k2 = np.zeros((NE, n)); k3 = np.zeros((NE, n)); k4 = np.zeros((NE, n))
    ph = np.zeros((NE, n)); g = np.zeros((NE, n)); gb = np.zeros((NE, n)); xl = np.zeros(NE); dx = np.zeros(NE)
    H = np.empty((NT, 6)); nh = 0; lR = np.log(R0); u = u0; pk = 0.; code = -1; st = 0; ks = 0
    sh = []; sm = []; slp = []
    while True:
        if st % 4 == 0:
            for _ in range(8 if st == 0 else 1):
                h, lev, pos, ne, ch = regrid(h, lev, pos, ne, n, A, B, M, Vi, tol, NE)
                if not ch: break
            for e in range(ne): dx[e] = 2.**(-lev[e]); xl[e] = pos[e]*dx[e]
        G, mm, sp = rhs(h, xl, dx, ne, n, X, D, S, Q, w, k1, ph, g, gb); R = np.exp(lR)
        if ks < len(usnap) and u >= usnap[ks]:
            sh.append(h[:ne].copy()); slp.append(np.stack((lev[:ne], pos[:ne]))); sm.append((u, R)); ks += 1
        pk = max(pk, mm)
        if st % every == 0 and nh < NT:
            b = 0.; bx = 0.
            for e in range(ne):
                for i in range(n):
                    m = 1-gb[e, i]/g[e, i]
                    if m > b: b = m; bx = xl[e]+dx[e]*(X[i]+1)/2
            H[nh] = (u, h[0, 0], mm, R, k1[0, 0]/R, bx); nh += 1
        if not (mm < mth): code = 1; break
        if R < 1e-3*R0 or u > umax or (pk > .3 and mm < mdis): code = 0; break
        if nh >= NT or ne > NE-4: code = -2; break
        dt = cfl/(sp*n*n)
        a1 = -G/2
        G, m_, s_ = rhs(h+dt/2*k1, xl, dx, ne, n, X, D, S, Q, w, k2, ph, g, gb); a2 = -G/2
        G, m_, s_ = rhs(h+dt/2*k2, xl, dx, ne, n, X, D, S, Q, w, k3, ph, g, gb); a3 = -G/2
        G, m_, s_ = rhs(h+dt*k3, xl, dx, ne, n, X, D, S, Q, w, k4, ph, g, gb); a4 = -G/2
        for e in range(ne):
            for i in range(n): h[e, i] += dt/6*(k1[e, i]+2*k2[e, i]+2*k3[e, i]+k4[e, i])
        u += dt/6*R*(1+2*np.exp(dt/2*a1)+2*np.exp(dt/2*a2)+np.exp(dt*a3))
        lR += dt/6*(a1+2*a2+2*a3+a4); st += 1
    return code, u, np.exp(lR), H[:nh].copy(), h[:ne].copy(), np.stack((lev[:ne], pos[:ne])), sh, slp, sm, st

NODES = {}
def getops(n):
    if n not in NODES: NODES[n] = ops(n)
    return NODES[n]

def run(f, R0, n=10, tol=1e-8, cfl=1., mth=.9, umax=1e9, mdis=0., l0=4, NT=200000, usnap=(), every=4, state=None, u0=0.):
    """f(r) -> h on the first cone; or state = (h, levpos) plus optional perturbation already added"""
    O = getops(n)
    if state is None:
        ne = 2**l0; lev = np.full(ne, l0); pos = np.arange(ne)
        # resolve the data before the first step by exact re-evaluation
        for _ in range(12):
            d = .5**lev; r = R0*(pos[:, None]*d[:, None]+d[:, None]*(O[0]+1)/2); h = f(r); c = h@O[7].T
            bad = abs(c[:, -1])+abs(c[:, -2]) > .1*tol
            if not bad.any(): break
            L2 = []
            for l, p, b in zip(lev, pos, bad): L2 += [(l+1, 2*p), (l+1, 2*p+1)] if b else [(l, p)]
            lev = np.array([a for a, _ in L2]); pos = np.array([a for _, a in L2])
    else: h, (lev, pos) = state
    return evolve(np.ascontiguousarray(h), lev.astype(np.int64), pos.astype(np.int64), R0, u0, O, tol, cfl, mth, umax, mdis, NT, np.array(usnap, float), every)

def gauss(A, r0, w):
    """h = (r phi)' for phi = A (r/r0)^2 exp(-(r-r0)^2/w^2)"""
    return lambda r: A*(r/r0)**2*np.exp(-((r-r0)/w)**2)*(3-2*r*(r-r0)/w**2)

if __name__ == '__main__':
    import time
    O = ops(10); x = O[0]; s = (x+1)/2
    assert abs(O[3]@s**3-(s**3-s**3/4)/np.where(s > 0, s, 1)).max() < 1e-12; assert abs(O[1]@x**5-5*x**4).max() < 1e-11
    assert abs(O[2]@x**4-(x**5+1)/5).max() < 1e-13
    v = np.concatenate([((x-1)/2)**7, ((x+1)/2)**7]); assert abs(O[6]@v-x**7).max() < 1e-12
    run(gauss(.01, 2., .5), 5.)
    for A in (.05, .2, .3, .5):
        t = time.time(); o = run(gauss(A, 2., .5), 5.); print(A, o[0], o[1], o[3][:, 2].max(), o[-1], len(o[4]), time.time()-t)
