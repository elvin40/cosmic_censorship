"""mass-loss equation along the past cone, dm/du = -(r^2/g)(dphi/du)^2, not used by the evolution"""
from state import *
A = .18135946875220; us = 5.0217898807; X = getops(10)
def phi_at(h, lp, n, x):
    X_, D, S, Q, A_, B, M, Vi, w = getops(n); ne = len(h); dx = .5**lp[0]; xl = lp[1]*dx; z = [np.zeros((ne, n)) for _ in range(4)]; rhs(h, xl, dx, ne, n, X_, D, S, Q, w, *z)
    return [ev(z[q], xl, dx, Vi, np.array([x]))[0] for q in (1, 2, 3)]
for dT in (.04, .02, .01):
    T, t, H, M, o = profiles(lambda s: run(gauss(A, 2., .5), 5., usnap=s, **MID), us, 3., 7.5, dT=dT, per=1.7227); r = np.exp(-t); u = np.array([s[0] for s in o[8]]); R = np.array([s[1] for s in o[8]])
    v = np.array([phi_at(o[6][k], o[7][k], 10, r[k]/R[k]) for k in range(len(T))]); m = r/2*(1-v[:, 2]/v[:, 1]); du = np.diff(u); rm = (r[1:]+r[:-1])/2; gm = (v[1:, 1]+v[:-1, 1])/2
    L = np.diff(m); Rr = -rm**2/gm*np.diff(v[:, 0])**2/du; q = len(L)*3//4; print('dT %.3f  max |lhs-rhs|/max|lhs| per e-fold %.2e' % (dT, (np.abs(L-Rr)/r[1:]).max()/(np.abs(L)/r[1:]).max()), 'integrated ratio', L[:q].sum()/Rr[:q].sum())
