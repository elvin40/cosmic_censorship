"""k = 1: growth rate of a jump in the density gradient at the sonic point (Harada gr-qc/0109042, eq. 4.20)
equals 2a-1, a = mu/(1-mu): the rate of a jump in d_s theta for the scalar field. Run: ../.venv/bin/python check_stiff.py"""
import sympy as sp
y, S, eta, z = sp.symbols('y S eta z', positive=True)
k = 1
ew = 1 / (eta * S**4)                                    # (2.17), a_omega = 1, k = 1
S2 = sp.solve(sp.Eq(k * y, (1 + k)**2 * ew * eta / 4), S)  # regularity (3.2)
S0 = [s for s in S2 if s.is_positive][0]
con = lambda e: (1 - y)**2 - (k + y)**2 + (1 + k)**2 * ew.subs(eta, e) / S**2 * (1 - y * e * S**2)  # (2.31), V^2 = k
e0 = sp.solve(sp.Eq(con(eta).subs(S, S0), 0), eta)[0]
mu = sp.simplify(y * e0 * S0**2)                          # 2m/R = M/S = y eta S^2
a = sp.simplify(mu / (1 - mu))
VpV = 2 * (1 - y) / (1 + k)                               # from (2.23), (2.29) at k = 1: V'/V = -2 S'/S
print('a =', a, '; rate - (2a-1) =', sp.simplify(1 - 2 * VpV - (2 * a - 1)))
assert sp.simplify(a - y) == 0 and sp.simplify(1 - 2 * VpV - (2 * a - 1)) == 0
