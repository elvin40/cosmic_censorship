"""Identities of ATOMS.md: symbolic (sympy) from the double-null equations. Lam = Omega^2/4 = lam c = b nu, with r_v=lam, r_y=-nu, 1-mu = nu lam/Lam."""
import sys;sys.path.append('<repo>/feedback/.venv/lib/python3.13/site-packages')
from sympy import *
y,v,m=symbols('y v m');r,p,L=[Function(n)(y,v) for n in ('r','phi','Lam')];ryv=-(r.diff(y)*r.diff(v)+L*(1-m**2*r**2*p**2))/r;pyv=-(r.diff(y)*p.diff(v)+r.diff(v)*p.diff(y))/r-m**2*L*p
sub=lambda e:expand(simplify(e.subs(p.diff(y,v),pyv).subs(r.diff(y,v),ryv)))
M=r*(1+r.diff(y)*r.diff(v)/L);S=L*M/r**3
print('m=0: r_yv + S r =',simplify(sub(r.diff(y,v)+S*r).subs(m,0)));psi=r*p
print('m=0: psi_yv + S psi =',simplify(sub(psi.diff(y,v)+S*psi).subs(m,0)))
print('m: r_yv + S r =',factor(simplify(sub(r.diff(y,v)+S*r))),'; psi_yv + S psi =',factor(simplify(sub(psi.diff(y,v)+S*psi))))
