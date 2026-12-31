"""Exact identities for SS_EXTERIOR.md Section 3 (sympy). Every printed value must be 0."""
from sympy import *
k,s,r,X,H,l,R2=symbols('k s rho X H lam R2',positive=True); q=1-k**2; kap=k**2/q; be=k/(1+k)
fr=r-r**2-2*k*r*X-X**2; fX=X/q-k*r/q-2*r*X                       # d/dL
d=lambda F:diff(F,r)*fr+diff(F,X)*fX+diff(F,R2)*2*r*R2+diff(F,s)*s   # L-derivative; R2=r^2 area factor, s=e^L
P=R2; A=X*R2/s; B=2*r*R2/s; D=2*A-B; C=be*B+d(B)
V=1/P
print('P_s-B       ',simplify(d(P)/s-B))
print('sD_s-kap D+C',simplify(d(D)-kap*D+C))
print('C_s eq      ',simplify(d(C)/s+V*(k*B*C+k*C*D+(1+k)*(1+kap)*B*D+((be+1)/2+kap)*D**2)))
print('B_s eq      ',simplify(d(B)/s+V*(k*B**2+(1+k)*B*D+D**2/2)))
sub={X:r*H}
fH=simplify((fX.subs(sub)-H*fr.subs(sub))/r)
print('H_L general ',simplify(fH-(k/q*(k*H-1)+r*H*(H**2+2*k*H-1))))
print('H_L at H=1  ',simplify(fH.subs(H,1)-k*(2*r-1/(1+k))),' at H=-1',simplify(fH.subs(H,-1)-k*(2*r-1/(1-k))))
ell=r+k*X-Rational(1,2); e1=(fr+k*fX).subs(r,Rational(1,2)-k*X)
print('ell_L on ell=0',simplify(e1+(3*k**2-1)*(1+2*(1-k)*X)*(1-2*(1+k)*X)/(4*q)))
eq=numer(together(fH.subs(r,1/(1+2*k*H+H**2)))); print('equilibria  ',simplify(fH.subs(r,1/(1+2*k*H+H**2))*q*(1+2*k*H+H**2)-(H**2-1)*(H+k)))
J=Matrix([fr,fX]).jacobian([r,X])
for sg in(1,-1):
    r0=1/(2*(1+sg*k)); J0=J.subs({X:sg*r0}).subs(r,r0); print('saddle',sg,'trace,det residual',simplify(J0.trace()-sg*k/q),simplify(J0.det()+1/q))
# Jacobian entries in (rho,H) used in 3.4
frH=fr.subs(sub); JH=Matrix([frH,fH]).jacobian([r,H])
print('S- entries',[simplify(e) for e in JH.subs({H:1}).subs(r,1/(2*(1+k)))-Matrix([[-1,-1/(2*(1+k))],[2*k,kap+(1+2*k)/(1+k)]])])
print('S+ entries',[simplify(e) for e in JH.subs({H:-1}).subs(r,1/(2*(1-k)))-Matrix([[-1,1/(2*(1-k))],[2*k,kap+(1-2*k)/(1-k)]])])
