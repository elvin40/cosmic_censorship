"""Second reader: exact identities behind the all-k proof. Every line is an assert."""
import sympy as sp
K,w,p,x,s,k,r,y1,m,W,om=sp.symbols('K w p x s k r y1 m W omega',positive=True)
q=1-K;ka=K/q;z0=lambda e: sp.simplify(sp.together(e))==0
wp=ka*(1-w)+p*w*(w**2/K+2*w-1);pp=-p-p**2*(1+2*w+w**2/K)
I=2*w*(1+w)*p-ka*(1-w)
Ip=sp.diff(I,w)*wp+sp.diff(I,p)*pp
assert z0(Ip.subs(p,ka*(1-w)/(2*w*(1+w)))+ka*(1-2*ka)*(1-w)*(1+2*w)/(1+w)**2);print('1 I-prime on I=0')
# center series: x=1-e^{-l}, d/dl=(1-x)d/dx
a1,a2,a3,b0,b1=sp.symbols('a1 a2 a3 b0 b1')
ws=a1*x+a2*x**2+a3*x**3;ps=1/x+b0+b1*x
e1=sp.series(sp.expand((1-x)*sp.diff(ws,x)-wp.subs({w:ws,p:ps})),x,0,2).removeO()
e2=sp.series(sp.expand(((1-x)*sp.diff(ps,x)-pp.subs({w:ws,p:ps}))*x**2),x,0,3).removeO()
sol=sp.solve([sp.expand(e1).coeff(x,0),sp.expand(e1).coeff(x,1),sp.expand(e2).coeff(x,1)],[a1,a2,b0],dict=True)[0]
ser=sp.series(sp.expand(I.subs({w:ws,p:ps}).subs(sol)),x,0,2).removeO()
assert z0(ser+K*(1-3*K)*x/(3*q**2));print('2 I at the center =',sp.factor(ser),sol)
s1=(1+1/K)/(1-ka);assert z0(4-ka*s1-3*(1-3*K)/(1-2*K));print('3 I/p on the c=0 curve')
# mass function g: g' = p(1+g)(H^2-g), so g>=0
Kk=k**2;H=w/k;qq=1-Kk;g=(k-qq*p*H)**2/(1+qq*p)-qq*H**2*p
gp=(sp.diff(g,w)*wp+sp.diff(g,p)*pp).subs(K,Kk)
assert z0(gp-p*(1+g)*(H**2-g));print('4 g-prime = p(1+g)(H^2-g)')
# constraint at the cone => J = -(1+s)G + O(t^m1)
m0=-(Kk*(2+Kk+s)*r/(2*(1+Kk))+k*(1+s)*W/(1+Kk))/(s-Kk)
J=Kk*(2+Kk+s)*r-2*(1+Kk)**2*m0;G=(Kk*(2+Kk+s)*r+2*k*(1+Kk)*W)/(Kk-s)
assert z0(J+(1+s)*G);print('5 J=-(1+sigma)G on the constraint')
# large-sigma decomposition: X with r = -(q/s) y1 + rh
g_,rho,rh,Ph=sp.symbols('g rho rh Phi');R=-(qq/s)*y1+rh;Q=1-qq*rho
X=rho*((Q*g_*(2+g_)+s*g_)*R-2*Q*(1+g_)**2*m)+g_*(2*qq*rho-1)*y1
R1=rho*Q*g_*(2+g_)*R-2*rho*Q*(1+g_)**2*m+s*g_*rho*rh
assert z0(X-(-g_*Q*y1+R1))
v=-g_*rho*Q;fW=Ph*X-k*y1+v*(W-Ph*R)
assert z0((fW-X/k)-((1/k-Ph)*g_*Q-k)*y1-(Ph-1/k)*R1-v*(W-Ph*R));print('6 identities of 4.6')
# homogeneous solution at K=1/3 is the curve I=0
assert z0(sp.simplify(Ip.subs(K,sp.Rational(1,3)).subs(p,(1-w)/(4*w*(1+w)))));print('7 K=1/3: I=0 invariant')
# F(-1)
b,g2,l0,c,a,ph=sp.symbols('bS gS l0 c a ph')
bS,bT,gS,gT=-l0*(1+Kk),-2*k*l0,-Kk*(1+Kk/qq)*c,0
F=((bS-ph*bT)*gT-bT*(gS-ph*gT))/a**2;assert z0(F+2*k**3*(1+Kk/qq)*l0*c/a**2);print('8 F(-1) =',sp.factor(F))
