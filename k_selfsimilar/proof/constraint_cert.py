"""Closes the u-mass gap of THEOREM.md 5.4 by exact computer algebra (no floats, no balls). See REFEREE.md 3.
Run: ../verify/.venv/bin/python constraint_cert.py   (needs sympy; about 10 s)
Checks, all as exact identities of rational functions:
 1. fields.bulk is the mode form of the linearization of SZ (2.18), (2.19), (2.21) around the k-self-similar background,
    and g_of is the background mass relation (both mass equations of the background).
 2. C (below) is the linearized u-mass equation SZ (2.20) for a mode, with th m eliminated by the z-mass equation.
 3. th C = -rho H^2 C along every solution of fields.bulk.
 4. In the center variables of fields.center, C = x * (rational function with denominator 2 q^2 rt^2 != 0 at x = 0).
Consequence: for a solution with bounded center variables (Lemma C), C -> 0 as x -> 0 and rho H^2 = -rt eta^2 x is bounded,
so C(t) = C(t1) exp(-int rho H^2 dlog t) = 0 for all 0 < t < 1."""
import sympy as sp
from fields import bulk, g_of, to_bulk

s, z, eps, sig, k = sp.symbols('s z epsilon sigma k'); q = 1 - k**2
half = sp.Rational(1, 2)
fn = {nm: sp.Function(nm)(z) for nm in ('R', 'P', 'M', 'a', 'b', 'c')}        # background R, Phi, M; mode profiles a=r, b=Psi, c=m
r = sp.exp(-s)*fn['R'] + eps*sp.exp(sig*s)*fn['a']
Psi = sp.exp(-s)*fn['R']*fn['P'] + eps*sp.exp(sig*s)*fn['b']
m = sp.exp(-s)*fn['M'] + eps*sp.exp(sig*s)*fn['c']
phi = Psi/r + k*s                                                              # SZ (2.17): Psi = r phi + k log(-u) r, s = -log(-u)
du = lambda f: sp.exp(s)*(sp.diff(f, s) + q*z*sp.diff(f, z))                   # SZ (2.15)
dv = lambda f: sp.exp(q*s)*sp.diff(f, z)
mu = 2*m/r
E = [du(dv(r)) - mu/(1 - mu)*du(r)*dv(r)/r,                                    # (2.18)
     du(dv(Psi)) + k*sp.exp(s)*dv(r) - du(dv(r))*Psi/r,                        # (2.19)
     du(m) - half*r**2*(1 - mu)*du(phi)**2/du(r),                              # (2.20)
     dv(m) - half*r**2*(1 - mu)*dv(phi)**2/dv(r)]                              # (2.21)
def jets(e):
    for nm, f in fn.items():
        for d in (2, 1): e = e.subs(sp.Derivative(f, (z, d)), sp.Symbol(f'{nm}{d}'))
        e = e.subs(f, sp.Symbol(f'{nm}0'))
    return e
J = {n: sp.Symbol(n) for n in ('R0 R1 R2 P0 P1 P2 M0 M1 a0 a1 a2 b0 b1 b2 c0 c1').split()}
Z = [sp.simplify(jets(e.subs(eps, 0))).subs(s, 0) for e in E]                  # background residuals (s-free up to a factor)
L = [sp.simplify((jets(sp.diff(e, eps).subs(eps, 0))*f).subs(s, 0)) for e, f in zip(E, (1, 1, 1, 1))]
# the residuals are homogeneous in e^s; s = 0 loses nothing. Check: d/ds of (residual * its weight) vanishes.
for e, wgt in zip(E, (-(q + sig + 1), -(q + sig + 1), -(sig + 1), -(sig + q))):
    lin = jets(sp.diff(e, eps).subs(eps, 0))*sp.exp(wgt*s)
    assert sp.simplify(sp.diff(lin, s)) == 0, 'mode ansatz does not separate'
M1s = sp.solve(Z[3], J['M1'])[0]
(M0s,) = sp.solve(sp.together(Z[2].subs(J['M1'], M1s)), J['M0'])
R2s = sp.solve(Z[0], J['R2'])[0]; P2s = sp.solve(Z[1].subs(J['R2'], R2s), J['P2'])[0]
a2s = sp.solve(L[0], J['a2'])[0]; b2s = sp.solve(L[1].subs(J['a2'], a2s), J['b2'])[0]; c1s = sp.solve(L[3], J['c1'])[0]
on = lambda e: sp.cancel(sp.together(e.subs({J['a2']: a2s, J['b2']: b2s, J['c1']: c1s}).subs({J['R2']: R2s, J['P2']: P2s}).subs(J['M0'], M0s)))
R0, R1, P0, P1 = J['R0'], J['R1'], J['P0'], J['P1']
rb, H = z*R1/R0, R0*P1/R1                                                      # rho = thR/R, H = R thPhi/thR, th = z d/dz
U = [rb, H, P0, J['a0'], z*J['a1'], J['b0'], z*J['b1'], J['c0']]
F = bulk(k, q, sig, U, 1)
th_bg = [z*(R1/R0 + z*J['R2']/R0 - z*R1**2/R0**2), z*(P1 + R0*J['P2']/R1 - R0*P1*J['R2']/R1**2), z*P1]
th_y = [z*J['a1'], z*(J['a1'] + z*J['a2']), z*J['b1'], z*(J['b1'] + z*J['b2']), z*J['c1']]
assert sp.cancel(sp.together(2*M0s/(R0 - 2*M0s) - g_of(k, q, rb, H))) == 0, 'g_of'
assert all(on(x - y) == 0 for x, y in zip(th_bg + th_y, F)), 'check 1: bulk is not the linearization'
print('1 ok: fields.bulk = linearized (2.18), (2.19), (2.21) in mode form; g_of = background mass relation')

b_, H_, Ph, y0, y1, y2, y3, y4 = sp.symbols('rho H Phi r thr W thW m')
V = [b_, H_, Ph, y0, y1, y2, y3, y4]
def Cfun(k, q, sig, V):
    rho, H, Phi, r, r_, W, W_, m = V
    P = k + q*rho*H; w1 = 1 - q*rho; g = g_of(k, q, rho, H); om = 1/(1 + g)
    thm = bulk(k, q, sig, V, 1)[7]
    return (sig*m + q*thm + (r*(1 - g*om/2) - m)*P*P/w1 + om*P*((sig + 1 - q*rho)*(W - Phi*r) + q*(W_ - Phi*r_ - rho*H*r))/w1
            + om*P*P*(sig*r + q*r_)/(2*w1*w1))
C = Cfun(k, q, sig, V)
assert on(C.subs(dict(zip(V, U))) - L[2]) == 0, 'check 2: C is not the linearized u-mass equation'
print('2 ok: C = linearized u-mass residual (2.20) of a mode, on solutions of the z-mass equation')
assert sp.cancel(sp.together(sum(sp.diff(C, u)*f for u, f in zip(V, bulk(k, q, sig, V, 1))) + b_*H_**2*C)) == 0, 'check 3'
print('3 ok: th C = -rho H^2 C along fields.bulk')
x, rt, eta = sp.symbols('x rt eta'); Y = sp.symbols('Y0:5')
num, den = sp.fraction(sp.cancel(sp.together(Cfun(k, q, sig, to_bulk(x, [rt, eta, Ph, *Y], 1)))))
assert sp.expand(num.subs(x, 0)) == 0 and sp.factor(den.subs(x, 0) - 2*q**2*rt**2) == 0, 'check 4'
print('4 ok: C = x * N/D in center variables, D(x=0) = 2 q^2 rt^2')

# Extra referee checks (not part of the u-mass argument).
# 5. fields.center is fields.bulk in center variables: x dU/dx = -(x/(1-x)) bulk(U), U = to_bulk(x, v); and center(0, v0) = 0.
from fields import center
v = [rt, eta, Ph, *Y]; Uc = to_bulk(x, v, 1); Fc = center(k, q, sig, x, v, 1); Fb = bulk(k, q, sig, Uc, 1)
assert all(sp.cancel(sp.together(x*sp.diff(u, x) + sum(sp.diff(u, a)*f for a, f in zip(v, Fc)) + x/(1 - x)*fb)) == 0 for u, fb in zip(Uc, Fb)), 'check 5'
for y0 in ((1, -1, 0, 0, 0), (0, 0, 1, -1, 0)):
    assert all(sp.simplify(f.subs(x, 0).subs(dict(zip(v, (1, k/(2*q), 0) + y0)))) == 0 for f in Fc), 'check 5: F(0, v0)'
print('5 ok: fields.center = fields.bulk in center variables; center(0, v0) = 0 for both columns')
# 6. Identities of Lemma K (THEOREM.md A.5.2): evolution of E1, E2 and the decompositions used for G1..G5.
rho, H, Phi, r, r_, W, W_, m = V; F = bulk(k, q, sig, V, 1)
th = lambda e: sum(sp.diff(e, a)*f for a, f in zip(V, F)); zero = lambda e: sp.cancel(sp.together(e)) == 0
g = g_of(k, q, rho, H); w1 = 1 - q*rho; Q = 1 + 2*k*H + H*H; gam = (2*k*q*H + q*q*rho*H*H + k*k*q)/w1 + q*H*H
X = rho*((w1*g*(2 + g) + sig*g)*r - 2*w1*(1 + g)**2*m) + g*(2*q*rho - 1)*r_; vv = -g*rho*w1
cr = k*k*(2 + k*k + sig); cm = 2*(1 + k*k)**2; Jv = cr*r - cm*m; Kv = -k*k*W - Jv/k; om = W_ - r_/k
E1 = r_ - rho*Jv/(1 + sig); E2 = om - rho*Kv/(q + sig); fr = X + k*k*r_; fW = Phi*X + vv*(W - Phi*r)
F1 = (fr - rho*Jv) + q*rho**2*Q*Jv/(1 + sig) - q*rho*(cr*r_ - cm*F[7])/(1 + sig)
F2 = (fW + k*k*rho*W) - (fr - rho*Jv)/k + q*rho**2*Q*Kv/(q + sig) - q*rho*(-k*k*W_ - (cr*r_ - cm*F[7])/k)/(q + sig)
br = gam*(2 + sig) + gam*(g + k*k) - q*g*(2 + g); bm = 2*gam*(2 + g + k*k) - 2*q*(1 + g)**2
assert zero(g - k*k - rho*gam) and zero(th(rho) - rho + rho**2*Q) and zero(th(H) - (k*k/q)*(H - 1/k) - rho*H*(H*H + 2*k*H - 1))
assert zero(q*th(r_) + (sig + k*k)*r_ - fr) and zero(q*th(om) + sig*om - (fW - fr/k))
assert zero(q*th(E1) + (sig + k*k)*E1 - F1) and zero(q*th(E2) + sig*E2 - F2)
assert zero(fr - rho*Jv - (rho*(2*q*g - gam)*r_ + rho**2*(br*r - bm*m))) and zero(fW + k*k*rho*W + rho**2*(gam - q*g)*W + vv*Phi*r - Phi*X)
print('6 ok: Lemma K identities for E1, E2, F1, F2, gam, beta_r, beta_m')
