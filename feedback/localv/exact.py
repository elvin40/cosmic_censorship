"""Exact checks for LOCALV.md: (1) identity with A=r(1-lambda); (2) transport equation of A; (3) reduction of the three-state form; (4) lines through zero; (5) interval arithmetic: (V) fails on the first cone."""
import sympy as sp
w0,w1,w2,S0,S1,S2,r=sp.symbols('w0 w1 w2 S0 S1 S2 r',positive=True)
A0=w0*r;A1=w1*r-w0*S1;A2=w2*r-2*w1*S1-w0*S2;rho=S1/S0;H=S2-S1**2/(2*S0);V=w2-rho*w1+rho**2*w0/2   # r'=-S'
print('1',sp.simplify(V/w0-(2*(A1/(2*A0)+S1/r-rho/2)**2+(2*A0*A2-A1**2)/(2*A0**2)+sp.Rational(3,2)*rho**2*S0/r+H/r)))
print('1b (V1)=S(V)+wH',sp.simplify(w0*S2+S0*w2-S1*w1-(S0*V+w0*H)))
lam,c,mu,R=sp.symbols('lam c mu R',positive=True);nu=c*(1-mu);Ky=(c-nu)/R  # nu=c(1-mu)=C gbar, K_y=C(g-gbar)/r
print('2',sp.simplify((-nu*(1-lam)+R*lam*Ky)-(c/R)*(mu*R-R*(1-lam))))
S,V_,T,b,p,q,sg,d,e=sp.symbols('S V T b p q sigma delta delta2',positive=True)
cs=b**2/(2*sg);ct=cs+p**2/(2*d);cv=ct+q**2/(2*e);bt=b+p;bv=bt+q;F=lambda c,x:c+x*x
def B(E1,E2,F1,F2,b1,b2): return E1*E2*(F1+F2-b1*b2)-E1*F1-E2*F2
Fs,Ft,Fv=F(cs,b),F(ct,bt),F(cv,bv);C=B(V_,T,Fv,Ft,bv,bt)+B(V_,S,Fv,Fs,bv,b)-2*B(S,T,Fs,Ft,b,bt)
W=T+S-2;ell=(T+2*S-4)*bt-S*b;Kq=(2*T+S-2)*Ft+S*Fs-T*bt**2-S*bt*b;pair=B(T,T,Ft,Ft,bt,bt)-B(T,S,Ft,Fs,bt,b)
print('3a',sp.simplify(C-(V_*W*(1+1/(2*e))*q**2+V_*ell*q+pair+(V_-T)*Kq)))
print('3b',sp.expand(sp.simplify(Kq-ell**2/(2*W)-(b**2*(W/2+2-2/W+(W+1)/sg)+b*p*(W-2*S+4+2*(S-2)/W)+p**2*(W/2-S+2-(S-2)**2/(2*W)+(2*T+S-2)/(2*d))))))
print('3c',sp.expand(sp.simplify(pair-((T-S)*(T-1+(2*T-1)/(2*sg))*b**2+T*(2*T-2-S)*b*p+(T*(T-1-S)+T*(2*T-1-S)/(2*d))*p**2))))
l,ro=sp.symbols('l rho');f=sp.exp(l)*(4*l**2+2*l-2*ro*l+ro**2/2)-ro**2/2
print('4',sp.simplify(sp.diff(f,l)-sp.exp(l)*((ro-2*l-2)**2/2+2*l**2+6*l)))
from mpmath import iv;iv.dps=40;M=lambda x,y=1:iv.mpf(x)/y
def state(L,b,c): E=iv.exp(L);return E-1,E*b,E*(c+b*b)
al,de,be,s=M(30),M(1,2),M(17,10),M(-7,10);ct=be**2/(2*al);t=state(al,be,ct);v=state(al+de,be+s,ct+s*s/(2*de));pp=M(1,100)
X=[pp*x+(1-pp)*y for x,y in zip(t,v)];rh=X[1]/X[0];f=lambda u:u[2]-rh*u[1]+rh*rh*u[0]/2
print('5 v(V)/y * exp(-L0) in',(f(v)-f(X))*iv.exp(-(al+de)),' L0 =',al+de)
print('5b (V1) there',((v[0]-X[0])*X[2]+X[0]*(v[2]-X[2])-(v[1]-X[1])*X[1])*iv.exp(-2*(al+de)))
