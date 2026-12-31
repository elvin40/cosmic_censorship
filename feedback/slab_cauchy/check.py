"""Small checks for SLAB_CAUCHY.md. 1: no focusing of the cones v=const of Kerr. 2: progressive waves in a slab."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ellipj
# --- 1. sin th = k cd(w|k^2), k = sin th_*, w = a int_{r+}^r dr/Q
x, wt = leggauss(400); x = (x+1)/2; wt = wt/2          # r = r+/x on (0,1)
worst = (9, None); worstw = (0, None)
for a in (0.05, 0.3, 0.6, 0.9, 0.99, 0.99999):
    rp = 1+np.sqrt(1-a*a)
    ths = np.linspace(1e-3, np.pi/2-1e-3, 1500)
    for xm in (0.999, 0.7, 0.4, 0.1, 1e-3, 0.0):        # r = rp/xm
        t = xm+(1-xm)*x; r = rp/t; D = r*r-2*r+a*a
        k = np.sin(ths)[:, None]
        w = (a*rp/t**2/np.sqrt((r*r+a*a)**2-a*a*k*k*D)*wt).sum(1)*(1-xm)
        sn, cn, dn, _ = ellipj(w, k[:, 0]**2)
        s = k[:, 0]*cn/dn
        th = np.arcsin(np.clip(s, 0, 1))
        d = np.gradient(th, ths)[2:-2].min(); q = (s/k[:, 0]).min()
        worst = min(worst, (min(d, q), a)); worstw = max(worstw, (w.max(), a))
print("1. min of d theta/d theta_* and sin theta/sin theta_*: %.4f (a=%g); max w %.4f <= arcsinh 1 = %.4f" % (*worst, worstw[0], np.arcsinh(1)))
z = 1/np.linspace(1e-6, 1, 200001); f = (z-1)/(z**2*(z*z+1)**1.5)*z**2
I = float(((f[1:]+f[:-1])/2).sum()*5e-6)
print("   bound (2.4): cos(arcsinh 1)-I = %.3f > 0, I = %.4f" % (np.cos(np.arcsinh(1))-I, I))
assert worst[0] > .7 and I < .1

# --- 2. psi_uv + a psi_v + V psi = 0, a = eps r^-1 <u>^-3/2, V = 6/(r^2)(1-2/r)/4, r = (v-u)/2 ; F_j compact, F_j' = F_{j-1}
from numpy.polynomial import polynomial as P
def bump(v):
    y = np.clip(v, -1+1e-9, 1-1e-9); return np.where(abs(v) < 1-1e-6, np.exp(-1/(1-y*y)+1), 0)
def run(vn, lam, M=3, nv=2400, du=.05):
    v = np.linspace(-1.2, 1.2, nv+1); h = v[1]-v[0]; PP = M+2
    # spectral differentiation of a smooth compactly supported function
    kk = 2*np.pi*np.fft.fftfreq(nv, h); g = (bump(v)*np.sin(lam*v))[:-1]; gh = np.fft.fft(g)
    F = [np.append(np.fft.ifft(gh*(1j*kk)**(PP-j)).real, 0)*lam**(-PP-1.) for j in range(M+1)]
    dF = np.append(np.fft.ifft(gh*(1j*kk)**(PP+1)).real, 0)*lam**(-PP-1.)
    A = lambda u: .5/((vn+v-u)/2)*(1+u*u)**-.75
    V = lambda u: 1.5/((vn+v-u)/2)**2*(1-4/(vn+v-u))
    us = np.arange(vn-6., -vn-du/2, -du)                 # inner end r = 3 outwards to r = vn
    c = np.linspace(-1.2, 1.2, 13); X = lambda f: np.interp(c, v, f)
    D = np.linalg.solve(np.vander(c, increasing=True).T, np.array([i*c**max(i-1, 0) if i else 0*c for i in range(13)])).T
    # db_{j+1}/du = -a b_{j+1} - (d_v d_u b_j + a d_v b_j + V b_j) on 13 nodes in v
    Ac = lambda u: .5/((vn+c-u)/2)*(1+u*u)**-.75; Vc = lambda u: 1.5/((vn+c-u)/2)**2*(1-4/(vn+c-u))
    def rhs(u, b):
        o = np.zeros_like(b); o[0] = -Ac(u)*b[0]
        for j in range(M): o[j+1] = -Ac(u)*b[j+1]-(D@o[j]+Ac(u)*(D@b[j])+Vc(u)*b[j])
        return o
    def rk(f, y, u, s):
        k1 = f(u, y); k2 = f(u+s/2, y+s/2*k1); k3 = f(u+s/2, y+s/2*k2); k4 = f(u+s, y+s*k3); return y+s/6*(k1+2*k2+2*k3+k4)
    b = np.zeros((M+1, 13)); b[0] = 1; sup = abs(b).max(1)
    for u in us[:-1]: b = rk(rhs, b, u, -du); sup = np.maximum(sup, abs(b).max(1))
    pol = np.linalg.solve(np.vander(c, increasing=True), b.T).T
    B = np.array([P.polyval(v, q) for q in pol]); dB = np.array([P.polyval(v, P.polyder(q)) for q in pol])
    out = []
    for m in range(M+1):                                 # exact evolution of the data of the expansion of order m
        p = dF*B[0]+sum(F[j]*dB[j] for j in range(m+1))+sum(F[j-1]*B[j] for j in range(1, m+1))
        cum = lambda q: np.concatenate(([0], np.cumsum((q[1:]+q[:-1])/2)*h))
        for u in us[::-1][:-1]: p = rk(lambda uu, q: -A(uu)*q-V(uu)*cum(q), p, u, du)
        tgt = dF+(sum(F[j-1]*0 for j in range(1, m+1)) if m else 0)
        out.append(abs(p-tgt).max())
    return abs(dF).max(), sup, out
for vn in (50, 200):
    prev = None
    for lam in (8, 16, 32):
        s, sup, e = run(vn, lam)
        print("2. v_n=%d lam=%d sup|F0'|=%.2f sup b_j=%s  errors M=0..3: %s" % (vn, lam, s, np.round(sup, 2), " ".join("%.1e" % q for q in e)), "" if prev is None else "orders %s" % np.round(np.log2(np.array(prev)/np.array(e)), 2))
        prev = e
