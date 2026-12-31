"""Printed linearized equations SZ (2.22)-(2.25) against the true linearization of (2.18)-(2.21), modulo the background equations."""
import sympy as sp
u, v, k, e = sp.symbols('u v k e'); half = sp.Rational(1, 2)
rk, fk, mk, rp, Pp, mp = [sp.Function(n)(u, v) for n in 'rk fk mk rp Pp mp'.split()]
L = sp.log(-u); Pk = rk*(fk + k*L); muk = 2*mk/rk
def eqs(r, Psi, m):
    ph = Psi/r - k*L; mu = 2*m/r
    return [sp.diff(r, u, v) - mu/(1 - mu)*sp.diff(r, u)*sp.diff(r, v)/r,
            sp.diff(Psi, u, v) + k/(-u)*sp.diff(r, v) - sp.diff(r, u, v)*Psi/r,
            sp.diff(m, u) + r/sp.diff(r, u)*sp.diff(ph, u)**2*m - half*r**2/sp.diff(r, u)*sp.diff(ph, u)**2,
            sp.diff(m, v) + r/sp.diff(r, v)*sp.diff(ph, v)**2*m - half*r**2/sp.diff(r, v)*sp.diff(ph, v)**2]
full = eqs(rk + e*rp, Pk + e*Pp, mk + e*mp)
true = [sp.diff(x, e).subs(e, 0).doit() for x in full]
bg = eqs(rk, Pk, mk)
d = sp.diff; X = muk/(1 - muk)
def mass(w):                                                   # printed (2.24) for w = u, (2.25) for w = v, lhs - rhs
    t = rk/d(rk, w)*d(fk, w); extra = k/(-u)*(1 - muk)*t if w == u else 0
    return (d(mp, w) + rk/d(rk, w)*d(fk, w)**2*mp - (1 - muk)*t*d(Pp, w) + (1 - muk)*d(fk, w)*Pp
            + (half*t**2 + t*(fk + k*L))*(1 - muk)*d(rp, w)
            - (half*rk/d(rk, w)*d(fk, w)**2*muk + (1 - muk)*d(fk, w)*(fk + k*L) + extra)*rp)
printed = [d(rp, u, v) - X*d(rk, u)/rk*d(rp, v) - X*d(rk, v)/rk*d(rp, u) + muk*(2 - muk)/(1 - muk)**2*d(rk, u)*d(rk, v)/rk**2*rp
           - 2*d(rk, u)*d(rk, v)/((1 - muk)**2*rk**2)*mp,
           d(Pp, u, v) - X*d(rk, u)*d(rk, v)/rk**2*Pp - (X*Pk*d(rk, u)/rk**2 + k/(-u))*d(rp, v) - X*Pk*d(rk, v)/rk**2*d(rp, u)
           + muk*(3 - 2*muk)/(rk**3*(1 - muk)**2)*Pk*d(rk, u)*d(rk, v)*rp - 2/rk**3*Pk*d(rk, u)*d(rk, v)/(1 - muk)**2*mp,
           mass(u), mass(v)]
ruv = sp.solve(bg[0], d(rk, u, v))[0]
fuv = sp.solve(rk*d(fk, u, v) + d(rk, u)*d(fk, v) + d(rk, v)*d(fk, u), d(fk, u, v))[0]
def onbg(x):
    for _ in range(2): x = x.subs(d(rk, u, v), ruv).subs(d(fk, u, v), fuv)
    return sp.simplify(x)
for n, (t, p) in zip(('2.22', '2.23', '2.24', '2.25'), zip(true, printed)):
    print(n, 'true - printed =', sp.factor(onbg(t - p)))
rpuv = sp.solve(true[0], d(rp, u, v))[0]
print('2.23 modulo linearized (2.18): true - printed =', sp.factor(onbg((true[1] - printed[1]).subs(d(rp, u, v), rpuv))))
