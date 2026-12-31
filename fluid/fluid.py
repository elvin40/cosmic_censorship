"""Self-similar critical solution of the p = w rho fluid, its unstable mode, and mu = 2m/r.
Equations: Koike-Hara-Adachi gr-qc/9607010 (gam = 1+w).  x = ln(-r/t), N = alpha/(a e^x), A = a^2, om = 4 pi r^2 a^2 rho.
Regular variables of u = z^2 (z = r / proper time left at the center): n = N z, v = V/z, q = om/u, A = 1 + u b.
Sonic point at u = us, tau = u/us in [0,1], Chebyshev collocation. Past light cone: N = 1. mu = 1 - 1/A, mu/(1-mu) = A-1."""
import json, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eig
from numpy.polynomial import chebyshev as C

BETA = 4.                                      # tau = (e^{beta s}-1)/(e^beta-1): more nodes near the center
smap = lambda tau: np.log1p(np.asarray(tau)*np.expm1(BETA))/BETA
def interp(T, M, tau):                         # evaluate grid function T at tau (slightly > 1 allowed)
    return C.chebval(2*smap(tau)-1, C.chebfit(2*smap(cheb(M)[0])-1, T, M))

def cheb(M):                                   # nodes tau in [0,1], d/dtau
    k = np.arange(M+1); s = np.cos(np.pi*k/M)
    c = np.r_[2, np.ones(M-1), 2]*(-1.)**k
    X = np.tile(s, (M+1, 1)).T; dX = X-X.T
    D = np.outer(c, 1/c)/(dX+np.eye(M+1)); D -= np.diag(D.sum(1))
    s = (1-s)/2; E = np.expm1(BETA); tau = np.expm1(BETA*s)/E; tau[-1] = 1
    return tau, (-2*D)*(E/(BETA*np.exp(BETA*s)))[:, None]   # tau[0]=0 center, tau[-1]=1 sonic

def terms(w, u, n, v, q, b):
    g = 1+w; V2 = u*v*v
    F1 = b-(2-g)*q                             # 2 n_u/n
    R2 = n*v*(3*(2-g)/2-(2+g)/2*(1+u*b)+(2-g)*u*q)
    R3 = n*((2-g)*w*q+(2-3*g)/2*b)
    con = -b+2*q*(1+w*V2+g*n*v)/(1-V2)         # (algebraic identity)/u
    return g, V2, F1, R2, R3, con

def resid(w, tau, D, us, n, v, q, b, radial=False):
    u = us*tau; g, V2, F1, R2, R3, con = terms(w, u, n, v, q, b)
    dn, dv, dq = D@n, D@v, D@q
    E1 = 2*dn/n-us*F1; E1[0] = n[0]-1
    Vx = (v+2*tau*dv)/(1-V2)                   # V_x/z/(1-V^2)
    E2 = (1+n*v)*(2+2*tau*dq/q)+g*(n+u*v)*Vx-R2
    E3 = w*(n+u*v)*2*dq/q/us+2*w*v+g*(1+n*v)*Vx-R3
    # radial=True: A_x equation in place of the algebraic identity (whose kappa version has a continuous spectrum)
    if radial: con = -b+2*q*(1+w*V2)/(1-V2)-(2*b+2*tau*(D@b))/(1+u*b)
    return np.r_[E1, E2, E3, con]

def cjac(f, y):
    J = np.empty((len(f(y)), len(y))); h = 1e-30
    for i in range(len(y)):
        yy = y.astype(complex); yy[i] += 1j*h; J[:, i] = f(yy).imag/h
    return J

def background(w, M, y):                       # y = (n,v,q,b on grid, us)
    tau, D = cheb(M); m = M+1
    def f(y):
        n, v, q, b = y[:4*m].reshape(4, m); us = y[-1]
        s = us*(1+n[-1]*v[-1])**2-w*(n[-1]+us*v[-1])**2
        return np.r_[resid(w, tau, D, us, n, v, q, b), s]
    for it in range(40):
        r = f(y); d = np.linalg.solve(cjac(f, y), -r)
        a = min(1, .3/np.max(np.abs(d)/(np.abs(y)+.1))); y = y+a*d
        if a == 1 and np.max(np.abs(d)/(np.abs(y)+1e-3)) < 1e-10: break
    return y, np.abs(f(y)).max(), it

def modes(w, M, y):
    """perturbation ~ exp(kappa s), lapse perturbation zero at the center -> gauge mode at kappa = 1"""
    tau, D = cheb(M); m = M+1; us = y[-1]; u = us*tau
    n, v, q, b = y[:4*m].reshape(4, m); g = 1+w; V2 = u*v*v
    J = cjac(lambda Y: resid(w, tau, D, us, *Y.reshape(4, m), radial=True), y[:4*m])
    S = np.zeros_like(J); i = np.arange(m)
    S[m+i, 2*m+i] = 1/q;   S[m+i, m+i] = g*u*v/(1-V2)
    S[2*m+i, 2*m+i] = w*v/q; S[2*m+i, m+i] = g/(1-V2)
    k = eig(J, -S, right=False); k = k[np.isfinite(k)]
    return k

def rhs_x(w):
    g = 1+w
    def f(x, Y):                               # Y = lnA, lnN, ln om, artanh V
        A, N, o = np.exp(Y[:3]); V = np.tanh(Y[3]); ch2 = np.cosh(Y[3])**2; G = g
        r1 = N*V*(3*(2-g)/2-(2+g)/2*A+(2-g)*o)
        r2 = N*((2-g)*w*o+(7*g-6)/2+(2-3*g)/2*A)
        a, bb, c, d = 1+N*V, G*(N+V), w*(N+V), G*(1+N*V); det = a*d-bb*c
        return [1-A+2*o*(1+w*V*V)*ch2, -2+A-(2-g)*o, (d*r1-bb*r2)/det, (a*r2-c*r1)/det]
    return f

def sonic_det(w, Y): N = np.exp(Y[1]); V = np.tanh(Y[3]); return (1+N*V)**2-w*(N+V)**2

def from_center(w, Dc, z0=None):
    g = 1+w; z0 = z0 or 1e-3/np.sqrt(Dc); u = z0*z0; v = -2/(3*g); b = 2*Dc*(1+g*v)
    Y0 = [np.log1p(u*b), -np.log(z0), np.log(Dc*u), np.arctanh(v*z0)]
    ev = lambda x, Y: sonic_det(w, Y)+1e-4; ev.terminal = True
    return solve_ivp(rhs_x(w), [np.log(z0), np.log(z0)+25], Y0, method='DOP853', rtol=1e-11, atol=1e-13, events=ev, dense_output=True)

def outward(w, M, y, dl):
    """continue analytically by the polynomial to tau = 1+dl, then integrate to large x"""
    m = M+1; us = y[-1]; T = y[:4*m].reshape(4, m)
    n, v, q, b = [interp(t, M, 1+dl) for t in T]
    u = us*(1+dl); z = np.sqrt(u)
    ev = lambda x, Y: Y[1]
    ev0 = lambda x, Y: Y[3]
    return solve_ivp(rhs_x(w), [np.log(z), np.log(z)+15], [np.log1p(u*b), np.log(n/z), np.log(q*u), np.arctanh(z*v)],
                     method='DOP853', rtol=1e-11, atol=1e-13, events=[ev, ev0], dense_output=True)
