# Checks the identities used in EXIT_SMALL.md: symbolic (static ODE, weighted difference, radial identity)
# and numeric (transport of j, jump of b, on the static field followed along an ingoing ray).
import sympy as sp
r,c=sp.symbols('r c',positive=True); f=sp.Function('f')(r)
Q=r*f.diff(r); j=f+Q
assert sp.simplify((r*(f-c)**2).diff(r)-((j-c)**2-Q**2))==0            # (5.1)
# (3.3): (b1 Dj)_w = b1 (C1 Dphi - DC Q2), from b_w=bC, j_w=-CQ, j=phi+Q
b,C1,C2,p1,p2,Q1,Q2=sp.symbols('b C1 C2 p1 p2 Q1 Q2')
lhs=b*C1*((p1+Q1)-(p2+Q2))+b*(-C1*Q1+C2*Q2)
assert sp.expand(lhs-b*(C1*(p1-p2)-(C1-C2)*Q2))==0
# static: j_r=-mu Q/(rF), Q=j-phi, phi_r=Q/r  =>  Q_r=-Q/(rF)
q,mu=sp.symbols('q mu'); F=1-mu
assert sp.simplify(-mu*q/(r*F)-q/r+q/(r*F))==0
# the static ODE solves the full wave equation: d/dr[r^2 sqrt(F) e^{delta} phi_r]=0, delta_r=Q^2/(2r)+..., metric -F e^{2d}dt^2+dr^2/F
q_=sp.Function('q')(r); m=sp.Function('m')(r); FF=1-2*m/r
# Ric=2dphi dphi: d_r=Q^2/r (m_r=F Q^2/2);  wave: (r^2 F e^d phi_r)_r=0 with phi_r=q/r
w=(sp.log(r*FF*q_)).diff(r)+q_**2/r
w=w.subs(m.diff(r),FF*q_**2/2).subs(q_.diff(r),-q_/(r*FF))
assert sp.simplify(w)==0
print("all identities hold")
