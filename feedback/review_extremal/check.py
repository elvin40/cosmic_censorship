"""Checks for REVIEW_EXTREMAL.md. Units G=c=1."""
import sympy as sp, numpy as np
r,M,a,th,k,e,x,F,be,f0=sp.symbols('r M a theta kappa epsilon x F beta f0',positive=True)
# 1 Kerr area and extremal value; first-order area gain at r=M+eps x
rp=M+sp.sqrt(M**2-a**2)
assert sp.simplify(4*sp.pi*(rp**2+a**2)-8*sp.pi*M*rp)==0
det=sp.sin(th)**2*((r**2+a**2)**2-(r**2-2*M*r+a**2)*a**2*sp.sin(th)**2)
d1=sp.diff(sp.sqrt(det/sp.sin(th)**2),r).subs({r:M,a:M})
c1=sp.simplify(2*sp.pi*sp.integrate(d1*sp.sin(th),(th,0,sp.pi))); print('1 c1 =',c1); assert sp.simplify(c1-8*sp.pi*M)==0
# 2 outgoing expansion of r=const spheres in extremal Kerr on a slice regular at the horizon is prop. to Delta: no zeroth/first order
# theta_+ theta_- = -|H|^2 with |H|^2=(Delta/Sigma)(d_r log sqrt det)^2, theta_- regular and nonzero => theta_+ ~ (r-M)^2
S=r**2+a**2*sp.cos(th)**2
H2=((r**2-2*M*r+a**2)/S*(sp.diff(det,r)/(2*det))**2).subs(a,M)
q=sp.series(sp.simplify(H2.subs({th:sp.pi/3,M:1})),r,1,3).removeO(); print('2 |H|^2 near r=M:',sp.factor(q))
assert sp.limit(H2.subs({th:sp.pi/3,M:1})/(r-1),r,1)==0
# 3 model with exact nonlinear dynamics: extremal RN + ingoing neutral null dust of mass beta eps^2 (M=1,Q=1), sphere r=1+eps x
Fv=1-2*(1+be*e**2)/r+1/r**2
s=sp.series(Fv.subs(r,1+e*x),e,0,3).removeO(); print('3 g^rr at 1+eps x =',sp.factor(s),' area gain - 4pi(M_final^2-1) =',sp.series(4*sp.pi*((1+e*x)**2-(1+be*e**2)**2),e,0,2))
assert sp.simplify(s-e**2*(x**2-2*be))==0
# 4 teleological event horizon in that model: before the pulse r_EH(v) tends to 1 only like 1/|v|: linear offset at finite v
import math
eps=1e-3; b=1.; rr=(1+b*eps**2)+math.sqrt((1+b*eps**2)**2-1); print('4 (r_EH-1)/eps after the pulse',(rr-1)/eps)
h=.01; y=rr
for _ in range(int(20/h)):            # dr/dv = (1-1/r)^2/2 backward 20 M
    y-=h*.5*(1-1/y)**2
print('  20M before the pulse',(y-1)/eps); assert (y-1)/eps>1.3
# 5 recoil: Bondi energy M_f cosh(chi) versus criterion A>8 pi E^2: fails for a/M close to 1; invariant mass always works
for av in (.99,.9999):
    for chi in (.01,.1,.5):
        s_=1+math.sqrt(1-av*av); print('5 a/M',av,'chi',chi,'A/(8 pi E^2)=',round(s_/math.cosh(chi)**2,4),' A/(8 pi m^2)=',round(s_,4))
# 6 reversed triangle: m(P)>=m(P-Q) for Q future causal
rng=np.random.default_rng(0); n=0
for _ in range(200000):
    p,qv=rng.normal(size=(2,3)); Pf=np.r_[math.sqrt(1+p@p),p]; Q=np.r_[np.linalg.norm(qv)*(1+abs(rng.normal())*rng.integers(0,2)),qv]
    P=Pf+Q; assert P[0]**2-P[1:]@P[1:]>=1-1e-9
print('6 ok')
# 7 two holes: component extremal with A1=8 pi m1^2, total area can exceed 8 pi (sum m)^2 ?
m1,m2=.1,.9; print('7 A_total/(8 pi M^2) with small extremal + large Schwarzschild',(m1**2+2*m2**2)/(m1+m2)**2)
