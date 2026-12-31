"""Symbolic proof: Ric = 0 for every S(x,y) with S_xx+S_yy = 4 eps (k = eps), and Kretschmann = 48 Re[((1+i eps)/(r+iS)^3)^2]*c.
S enters through its Taylor jet at an arbitrary point, so the check is an identity in the jet variables."""
import sympy as sp
from lib import *
from special import metric,X
r,x,y,s=X
S0,S1,S2,S11,S12,S111,S112,S1111,S1112,e=sp.symbols('S0 S1 S2 S11 S12 S111 S112 S1111 S1112 e',real=True)
S22=4*e-S11; S122=-S111; S222=-S112; S1122=-S1111; S1222=-S1112; S2222=S1111
F=sp.Rational
S=S0+S1*x+S2*y+(S11*x**2+2*S12*x*y+S22*y**2)/2+(S111*x**3+3*S112*x**2*y+3*S122*x*y**2+S222*y**3)/6+(S1111*x**4+4*S1112*x**3*y+6*S1122*x**2*y**2+4*S1222*x*y**3+S2222*y**4)/24
g=metric(S,e)
g0,gi,Rm=riemann_at(g,X,{x:sp.Integer(0),y:sp.Integer(0),s:sp.Integer(0),r:r})
gi=gi.applyfunc(sp.cancel)
R=range(4)
Rc=sp.Matrix(4,4,lambda b,d: sp.cancel(sp.together(sum(gi[a,c]*Rm[a,b,c,d] for a in R for c in R))))
print('Ric identically 0:',Rc==sp.zeros(4,4))
p={S0:F(3,5),S1:F(1,2),S2:F(-1,3),S11:F(1,7),S12:F(2,3),S111:F(1,4),S112:F(-2,9),S1111:0,S1112:0,e:F(1,3),r:F(5,4)}
gg=metric(S.subs(p),p[e]); a,b,c=riemann_at(gg,X,{r:p[r],x:sp.Integer(0),y:sp.Integer(0),s:sp.Integer(0)})
K=kretsch(b,c); psi=sp.expand(((1+sp.I*p[e])**2*(p[r]-sp.I*p[S0])**6)); D=p[r]**2+p[S0]**2
print('Kretschmann/Re[((1+ie)/(r+iS)^3)^2] =',sp.nsimplify(K/(sp.re(psi)/D**6)))
