"""Exact check of the energy balance (gain = 1 + loss) for every Kasner metric, and tidal values."""
import sympy as sp
t,u=sp.symbols('t u',positive=True); X=sp.symbols('x y z')
q=1+u+u*u; p=[-u/q,(1+u)/q,u*(1+u)/q]
E=[a*(1-a)/t**2 for a in p]; e=sum(a*a for a in E)          # B=0; E_ii=p_i(1-p_i)/t^2
# electric Weyl part from the metric: R_titi (orthonormal) = -a''/a with a=t^p
assert all(sp.simplify(-sp.diff(t**a,t,2)/t**a-Ei)==0 for a,Ei in zip(p,E)); assert sp.simplify(sum(E))==0
k=[a/t for a in p]                                          # contraction rate toward t=0
gain=sp.simplify(t*3*sum(ki*(e-2*Ei**2) for ki,Ei in zip(k,E))/e)
vol=t*t*t                                                   # volume of the past of O at time t, up to a constant: prod t^(1-p_i) * t^(sum p)
growth=sp.simplify(-t*sp.diff(e*vol,t)/(e*vol))
print('gain',gain,' growth of energy per unit log scale',growth,' loss through N',sp.simplify(gain-growth)); assert gain==3 and growth==1
S2=sum((a-sp.Rational(1,3))**2 for a in p); print('strain t*(tr k+sqrt6|S|) =',1+sp.sqrt(6*sp.simplify(S2)))
print('largest p(1-p)<=1/4: slack =',sp.factor(sp.Rational(1,4)-p[1]*(1-p[1])),',',sp.factor(sp.Rational(1,4)-p[2]*(1-p[2])))
