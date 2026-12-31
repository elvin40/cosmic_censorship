"""Second check of REFEREE.md section 3 (u-mass constraint). Own derivation from SZ (2.15), (2.17)-(2.21) as printed.
Does not import fields.py or constraint_cert.py. Run: .venv/bin/python check1.py  (exact sympy, about a minute)."""
import sympy as sp

half = sp.Rational(1, 2)
Z0 = lambda e: sp.cancel(sp.together(e)) == 0

# ---------- Part A: nonlinear identity with generic functions of (u, v) ----------
u, v, k = sp.symbols('u v k')
r, ph, m = [sp.Function(n)(u, v) for n in ('r', 'ph', 'm')]
mu = 2*m/r
W1 = sp.diff(r, u, v) - mu/(1 - mu)*sp.diff(r, u)*sp.diff(r, v)/r                       # (2.18)
Psi = r*ph + k*sp.log(-u)*r                                                             # (2.17)
W2 = sp.diff(Psi, u, v) + k/(-u)*sp.diff(r, v) - sp.diff(r, u, v)*Psi/r                 # (2.19)
wave = r*sp.diff(ph, u, v) + sp.diff(r, u)*sp.diff(ph, v) + sp.diff(r, v)*sp.diff(ph, u)
assert sp.simplify(W2 - wave) == 0                                                     # (2.19) is r times the wave equation of phi
E3 = sp.diff(m, u) + r/sp.diff(r, u)*sp.diff(ph, u)**2*m - half*r**2/sp.diff(r, u)*sp.diff(ph, u)**2   # (2.20)
E4 = sp.diff(m, v) + r/sp.diff(r, v)*sp.diff(ph, v)**2*m - half*r**2/sp.diff(r, v)*sp.diff(ph, v)**2   # (2.21)
ruv = sp.solve(W1, sp.diff(r, u, v))[0]
phuv = sp.solve(wave, sp.diff(ph, u, v))[0]
mv = sp.solve(E4, sp.diff(m, v))[0]
muv = sp.diff(mv, u)                                                                   # d_u of the v-mass equation
expr = sp.diff(E3, v) + r*sp.diff(ph, v)**2/sp.diff(r, v)*E3
expr = expr.subs(sp.diff(m, u, v), muv)
for _ in range(2):
    expr = expr.subs(sp.diff(r, u, v), ruv).subs(sp.diff(ph, u, v), phuv).subs(sp.diff(m, v), mv)
assert sp.simplify(expr) == 0
print('A ok: d_v E3 = -(r phi_v^2/r_v) E3 when (2.18), (2.19), (2.21) hold (generic functions)')

# ---------- Part B: mode form ----------
s, z, eps, sig = sp.symbols('s z epsilon sigma'); q = 1 - k**2
names = 'R P M a b c'.split()
fn = {n: sp.Function(n)(z) for n in names}
jet = {n: sp.symbols(f'{n}0 {n}1 {n}2') for n in names}
def tojet(e):
    for n in names:
        for d in (2, 1): e = e.subs(sp.Derivative(fn[n], (z, d)), jet[n][d])
        e = e.subs(fn[n], jet[n][0])
    return e
rr = sp.exp(-s)*fn['R'] + eps*sp.exp(sig*s)*fn['a']
PP = sp.exp(-s)*fn['R']*fn['P'] + eps*sp.exp(sig*s)*fn['b']
mm = sp.exp(-s)*fn['M'] + eps*sp.exp(sig*s)*fn['c']
pp = PP/rr + k*s                                         # phi = Psi/r - k log(-u), log(-u) = -s
du = lambda f: sp.exp(s)*(sp.diff(f, s) + q*z*sp.diff(f, z))          # (2.15)
dv = lambda f: sp.exp(q*s)*sp.diff(f, z)
mu = 2*mm/rr
E = [du(dv(rr)) - mu/(1 - mu)*du(rr)*dv(rr)/rr,
     du(dv(PP)) + k*sp.exp(s)*dv(rr) - du(dv(rr))*PP/rr,
     du(mm) + rr/du(rr)*du(pp)**2*mm - half*rr**2/du(rr)*du(pp)**2,
     dv(mm) + rr/dv(rr)*dv(pp)**2*mm - half*rr**2/dv(rr)*dv(pp)**2]
bg = [sp.simplify(tojet(e.subs(eps, 0))) for e in E]
lin = [sp.simplify(tojet(sp.diff(e, eps).subs(eps, 0))) for e in E]
bgw = [sp.simplify(e*sp.exp(w*s)) for e, w in zip(bg, (-q, -q, 0, 1 - q))]
linw = [sp.simplify(e*sp.exp(w*s)) for e, w in zip(lin, (-(q + sig + 1), -(q + sig + 1), -(sig + 1), -(sig + q)))]
assert all(s not in e.free_symbols for e in bgw + linw), 'ansatz does not separate'
R0, R1, R2 = jet['R']; P0, P1, P2 = jet['P']; M0, M1, _ = jet['M']
a0, a1, a2 = jet['a']; b0, b1, b2 = jet['b']; c0, c1, _ = jet['c']
M1s = sp.solve(bgw[3], M1)[0]
Ms = sp.solve(sp.together(bgw[2].subs(M1, M1s)), M0)
assert len(Ms) == 1; Ms = sp.cancel(Ms[0])               # background mass: algebraic in (z, R0, R1, P1)
R2s = sp.cancel(sp.solve(bgw[0], R2)[0].subs(M0, Ms))
P2s = sp.cancel(sp.solve(bgw[1], P2)[0].subs(R2, R2s).subs(M0, Ms))
def Dz(e, rules):                                        # total z-derivative on the jet space
    return sp.diff(e, z) + sum(sp.diff(e, x)*y for x, y in rules.items())
bgr = {R0: R1, R1: R2s, P0: P1, P1: P2s}
# consistency of the background: d/dz of the algebraic M equals M' from (2.21)
assert Z0(Dz(Ms, bgr) - M1s.subs(M0, Ms))
print('B1 ok: background M algebraic; both mass equations consistent with the two wave equations')
a2s = sp.solve(linw[0], a2)[0]; b2s = sp.solve(linw[1], b2)[0].subs(a2, a2s); c1s = sp.solve(linw[3], c1)[0]
onb = lambda e: sp.cancel(sp.together(e.subs({R2: R2s, P2: P2s}).subs(M1, M1s).subs(M0, Ms)))
C = onb(linw[2].subs(c1, c1s))                           # linearized (2.20) of a mode, c' removed with linearized (2.21)
rules = dict(bgr); rules.update({a0: a1, a1: onb(a2s), b0: b1, b1: onb(b2s), c0: onb(c1s)})
assert Z0(Dz(C, rules) + R0*P1**2/R1*C)
print('B2 ok: dC/dz = -(R Phi\'^2/R\') C on solutions of linearized (2.18), (2.19), (2.21); i.e. theta C = -rho H^2 C')

# REFEREE.md 3.2 printed formula for C (typed from the text, not imported)
rho, H = z*R1/R0, R0*P1/R1
g = (k + q*rho*H)**2/(1 - q*rho) + q*H*H*rho
assert Z0(2*Ms/(R0 - 2*Ms) - g)                          # g = mu/(1 - mu)
Pk = k + q*rho*H; w1 = 1 - q*rho; om = 1/(1 + g)
thm = onb(z*c1s); r_, W_, Phi, rv, Wv, mv_ = z*a1, z*b1, P0, a0, b0, c0
Cref = (sig*mv_ + q*thm + (rv*(1 - g*om/2) - mv_)*Pk**2/w1
        + om*Pk*((sig + 1 - q*rho)*(Wv - Phi*rv) + q*(W_ - Phi*r_ - rho*H*rv))/w1 + om*Pk**2*(sig*rv + q*r_)/(2*w1**2))
assert Z0(Cref - C)
print('B3 ok: the formula for C printed in REFEREE.md 3.2 equals my C')

# ---------- Part C: center ----------
x, Rt, at, bt, ct = sp.symbols('x Rt at bt ct')
Cc = sp.cancel(sp.together(C.subs({z: x - 1, R0: x*Rt, a0: x*at, b0: x*bt, c0: x**2*ct})))
num, den = sp.fraction(Cc)
print('C: den(x=0) =', sp.factor(den.subs(x, 0)), '| num(x=0) =', sp.factor(num.subs(x, 0)))
print('   lim C/x =', sp.factor(sp.cancel(sp.diff(num, x).subs(x, 0)/den.subs(x, 0))))
coef = sp.cancel(sp.together((R0*P1**2/R1).subs({z: x - 1, R0: x*Rt})))
print('   ODE coefficient R Phi\'^2/R\' in center variables =', coef, ' (analytic, zero at x = 0: regular point)')
# the fifth solution: c = c0 != 0 at the center (not center-regular)
Cbad = sp.cancel(sp.together(C.subs({z: x - 1, R0: x*Rt, a0: x*at, b0: x*bt})))
nb, db = sp.fraction(Cbad)
print('   with m(center) = c0 free: C(x=0) =', sp.factor(sp.cancel(nb.subs(x, 0)/db.subs(x, 0))))
