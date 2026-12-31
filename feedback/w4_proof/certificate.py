# Exact check of the hand proof (W4_PROOF.md Section 5). All arithmetic rational (sympy).
from sympy import *
U,b,g,P,e,m,s0,s1,r=symbols('U b g P e m s0 s1 rho',real=True)
R=Rational;be=g-U;D=s0-m
kap,x,y=R(1,60),R(1,30),R(1,60);al,eta,k,ep,dl,c,t=R(29,50),R(3,10),R(5,8),R(3,20),R(47,100),R(4,27),R(11,4)
dot={U:be,b:U-2*b,P:be**2-P,e:-g**2-e,m:U**2-3*m,s0:g**2-3*s0,s1:g**2-2*s1}
fl=lambda F:sum(diff(F,v)*w for v,w in dot.items())
F0=-D**2/2+P*s0+e*m+U**2*s0/3+R(2,3)*U**2*m-c*U**4-kap*(P+e+U**2)*s1+x*P*e+y*U**2*e
F1=2*P*s1+P**2+P*e+P*(al*U**2-k*b**2)+e*(eta*U**2-k*b**2)+ep*U**4-dl*b**4
F2=P**2
D0=(U**2+e)*m-e*U**2-U**4/2+P*s0; D1=2*P*s1-2*P*U*b; D2=P**2     # LM-L^2/2+e^2/2+P S0/d^2, L=e+U^2
T0=expand(D0+3*F0+fl(F0));T1=expand(D1+2*F1+fl(F1));T2=expand(D2+F2+fl(F2))
qP=(3-t)*g**2-(4-2*al-t)*U*g+(2-al)*U**2+3*k*b**2-2*(1+k)*U*b
qe=be**2-eta*U**2+2*eta*U*g+3*k*b**2-2*k*U*b
q4=al*U**2*be**2-eta*U**2*g**2+k*b**2*(2*U*g-U**2)+6*dl*b**4-4*dl*b**3*U-2*ep*U**4+4*ep*U**3*g
A0=P*(1-kap-x)*g**2+x*P*e+e*(x*be**2+2*y*U*g-kap*g**2)+R(3,2)*(D-R(4,9)*U*be)**2+(R(1,27)-kap-y)*U**2*g**2+R(1,54)*U**4
assert expand(T0-A0)==0
assert expand(T1-(P*(qP+t*(g**2-U*g))+e*qe+2*s1*be**2+q4))==0
assert expand(T2-2*P*be**2)==0
# P-terms with t: (1-kap-x) g^2 + rho t g(g-U) + 2 rho^2 (g-U)^2 >= 0
assert t**2<=8*(1-kap-x)
minors=lambda q,v:[Matrix(hessian(q,v)/2)[:i,:i].det() for i in range(1,len(v)+1)]
print('qP',minors(qP,(b,g,U)),'qe',minors(qe,(b,g,U)),'e at rho^0',minors(x*be**2+2*y*U*g-kap*g**2,(g,U)),'coef U^2g^2',R(1,27)-kap-y)
assert all(z>0 for q,v in((qP,(b,g,U)),(qe,(b,g,U)),(x*be**2+2*y*U*g-kap*g**2,(g,U))) for z in minors(q,v)) and R(1,27)-kap-y>0
# q4 : complete the square in g, remainder is b^2 times a positive quadratic
w=al-eta;sq=w*(U*g-(al*U**2-k*b**2-2*ep*U**2)/w)**2
rem=factor(expand(q4-sq));print('q4 remainder',rem)
rq=expand(rem/b**2);assert expand(q4-sq-b**2*rq)==0 and all(z>0 for z in minors(rq,(b,U)))
print('all exact checks passed; kappa',kap,'c',kap/2)
