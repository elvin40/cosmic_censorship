"""Referee check of Lemma 11. Kerr-Schild type test metric g = eta + phi dq dq, q = r-t, phi = eps log(2+r)/r * A(omega) * w(q):
the only large first derivative is d_q h_{LbLb} ~ eps log r / r. Section: r = v/(2(1+beta cos th)) on q = 0 (recoil beta).
Incoming null normal computed in g; generators followed to the past until t = -r_0*0.8. Printed: min and max over angles of
|X_th|/r and area/r^2 relative to the start, X(q)-independent, and the same with log-free phi."""
import numpy as np
def run(v, eps, beta, logon=True, n=9, steps=4000):
    A = lambda o: 1+0.8*o[0]*o[2]+0.6*o[1]
    amp = lambda r: (np.log(2+r) if logon else 1.0)/r
    w = lambda q: (1+q*q)**-0.8
    def phi(x):
        r = np.linalg.norm(x[1:]); return eps*amp(r)*A(x[1:]/r)*w(r-x[0])
    def L(x):
        r = np.linalg.norm(x[1:]); return np.concatenate([[1.0], x[1:]/r])      # k^mu = (1, omega), dq(k)=0
    eta = np.diag([-1., 1, 1, 1])
    def ham(x, p):   # H = 1/2 (eta^{-1}(p,p) - phi (k.p)^2), dq^sharp = k
        return 0.5*(-p[0]**2+p[1:]@p[1:]-phi(x)*(L(x)@p)**2)
    def rhs(z):
        x, p = z[:4], z[4:]; k = L(x); kp = k@p
        dx = eta@p-phi(x)*kp*k; dp = np.zeros(4)
        for i in range(4):
            d = 1e-5*max(1., 1e-3*np.linalg.norm(x[1:]) if i else 1.); e = np.zeros(4); e[i] = d
            if i: dp[i] = -(ham(x+e, p)-ham(x-e, p))/(2*d)
            else: dp[i] = -(ham(x+e, p)-ham(x-e, p))/(2*d)
        return np.concatenate([dx, dp])
    def start(a, b):
        S = lambda a, b: (lambda o, r: np.concatenate([[r], r*o]))(np.array([np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a)]), v/(2*(1+beta*np.cos(a))))
        x = S(a, b); d = 1e-5; T = np.array([(S(a+d,b)-S(a-d,b))/(2*d), (S(a,b+d)-S(a,b-d))/(2*d)])
        o = x[1:]/np.linalg.norm(x[1:]); p = np.concatenate([[-1.], -o])         # p_mu, incoming future: p_t<0
        for _ in range(60):   # Newton for p.T=0, H=0, p_t=-1
            Fv = np.array([p@T[0]/v, p@T[1]/v, ham(x, p)]); J = np.zeros((3, 3))
            for j in range(3):
                e = np.zeros(4); e[1+j] = 1e-6; J[:, j] = (np.array([(p+e)@T[0]/v, (p+e)@T[1]/v, ham(x, p+e)])-Fv)/1e-6
            dlt = np.linalg.solve(J, -Fv); p[1:] += dlt
            if abs(dlt).max() < 1e-13: break
        return np.concatenate([x, p])
    def flow(a, b):
        z = start(a, b); out = [z[:4].copy()]; s_end = -0.9*v*0.5*1.0; u = np.concatenate([[0], -np.geomspace(1e-3, -s_end, steps//10)])
        for s0, s1 in zip(u[:-1], u[1:]):
            H = s1-s0; k1 = rhs(z); k2 = rhs(z+H/2*k1); k3 = rhs(z+H/2*k2); k4 = rhs(z+H*k3); z = z+H/6*(k1+2*k2+2*k3+k4); out.append(z[:4].copy())
        return np.array(out)
    res = []
    for a in np.linspace(0.3, 2.8, n):
        b = 0.7; d = 1e-3
        Xa = (flow(a+d, b)-flow(a-d, b))/(2*d); Xb = (flow(a, b+d)-flow(a, b-d))/(2*d)/np.sin(a); x = flow(a, b)
        r = np.linalg.norm(x[:, 1:], axis=1); g = lambda X, Y: np.einsum('ij,ij->i', X@eta, Y)
        q = np.einsum('ij,ij->i', x[:, 1:]/r[:, None], Xa[:, 1:])-Xa[:, 0]
        ar = np.sqrt(np.maximum(g(Xa, Xa)*g(Xb, Xb)-g(Xa, Xb)**2, 0))/r**2; res.append([ar.min(), ar.max(), abs(q[0]), r[-1]/r[0]])
    R = np.array(res); return R[:, 0].min(), R[:, 1].max(), R[:, 2].max(), R[:, 3].max()
if __name__ == "__main__":
    print("v, beta, area/r^2 min, max, |X(q)| at start, r_end/r_start  (eps=0.05)")
    for beta in (0.0, 0.05):
        for v in (1e2, 1e3, 1e4, 1e5):
            r = run(v, 0.05, beta); print("%8.0e %.2f  %.4f %.4f %.1e %.2f" % ((v, beta)+r)); assert r[0] > 0.5
