# Independent linearization of Singh-Zheng (2.18)-(2.21) with the mode ansatz
# r = e^{-s}(R + eps e^{(sig+1)s} rho), Psi = e^{-s}(R*P + eps e^{(sig+1)s} w), m = e^{-s}(M + eps e^{(sig+1)s} n)
# so r_p = e^{sig s} rho(z). No simplify/solve: coefficient matrices only; linear solves are numeric (modes.py).
import sympy as sp

s, z, eps, sig, k = sp.symbols('s z eps sigma k')
q = 1 - k**2
F = {nm: sp.Function(nm)(z) for nm in ('R', 'P', 'M', 'a', 'b', 'c')}
R, P, M, rho, w, n = (F[x] for x in ('R', 'P', 'M', 'a', 'b', 'c'))
r = sp.exp(-s)*(R + eps*sp.exp((sig+1)*s)*rho)
Psi = sp.exp(-s)*(R*P + eps*sp.exp((sig+1)*s)*w)
m = sp.exp(-s)*(M + eps*sp.exp((sig+1)*s)*n)
Du = lambda f: sp.exp(s)*(sp.diff(f, s) + q*z*sp.diff(f, z))
Dv = lambda f: sp.exp(q*s)*sp.diff(f, z)
mu = 2*m/r
phi = Psi/r + k*s
E = [Du(Dv(r)) - mu/(1-mu)*Du(r)*Dv(r)/r,                    # (2.18)
     Du(Dv(Psi)) + k*sp.exp(s)*Dv(r) - Du(Dv(r))/r*Psi,       # (2.19)
     Du(m) - r**2/(2*Du(r))*Du(phi)**2*(1-mu),                # (2.20)
     Dv(m) - r**2/(2*Dv(r))*Dv(phi)**2*(1-mu)]                # (2.21)
rep = []
for nm, f in F.items():
    for d in (2, 1):
        rep.append((sp.Derivative(f, (z, d)), sp.Symbol(f'{nm}{d}')))
    rep.append((f, sp.Symbol(f'{nm}0')))
def flat(e):
    e = e.doit()
    for old, new in rep:
        e = e.subs(old, new)
    return e
pert = sp.symbols('a0 a1 a2 b0 b1 b2 c0 c1')
bgs = sp.symbols('R0 R1 R2 P0 P1 P2 M0 M1')
lin = [flat(sp.diff(e, eps).subs(eps, 0).subs(s, 0)) for e in E]
bg = [flat(e.subs(eps, 0).subs(s, 0)) for e in E]
Lmat = sp.Matrix([[sp.diff(l, p) for p in pert] for l in lin])   # 4 x 8, rows E1..E4
args = (z, sig, k) + bgs
lin_f = sp.lambdify(args, Lmat, 'numpy', cse=True)
bg_f = sp.lambdify((z, k) + bgs, bg, 'numpy', cse=True)
if __name__ == '__main__':
    print(Lmat.shape, [l.free_symbols - set(pert) - set(args) for l in lin])
