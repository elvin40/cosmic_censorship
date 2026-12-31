"""Exact checks for FEEDBACK.md 3.2 (c > 0 for 0<k^2<1/3). w=kH, p=-rho, prime = -t d/dt, K=k^2."""
from sympy import *
w,p,K,x=symbols('w p K x',positive=True); q=1-K; kap=K/q
wp=kap*(1-w)+p*w*(w**2/K+2*w-1); pp=-p-p**2*(1+2*w+w**2/K)
I=2*w*(1+w)*p-kap*(1-w)
dI=diff(I,w)*wp+diff(I,p)*pp
P=kap*(1-w)/(2*w*(1+w))
claim=-kap*(1-w)*(1-2*kap)*(1+2*w)/(1+w)**2
assert simplify(dI.subs(p,P)-claim)==0; print('I prime on I=0 OK:',claim)
# center series: x=1-t, prime=(1-x)d/dx ; w=w1 x+w2 x^2.., p=1/x+p0+p1 x
c=symbols('w1:5'); d=symbols('p0:4')
W=sum(c[i]*x**(i+1) for i in range(4)); Pp=1/x+sum(d[i]*x**i for i in range(4))
e1=expand((1-x)*diff(W,x)-wp.subs({w:W,p:Pp},simultaneous=True)); e2=expand(((1-x)*diff(Pp,x)-pp.subs({w:W,p:Pp},simultaneous=True))*x)
sol={}
for eqs in [(e1,0),(e2,0),(e1,1),(e2,1),(e1,2),(e2,2)]:
    E=simplify(eqs[0].coeff(x,eqs[1]).subs(sol)); fs=[s for s in E.free_symbols if s!=K]
    if fs:
        s=sorted(fs,key=lambda s:(int(s.name[1:]),s.name))[0]; r=solve(E,s); print(s,'=',factor(r[0])); sol[s]=r[0]
ser=series(I.subs({w:W,p:Pp},simultaneous=True).subs(sol),x,0,3).removeO()
print('I near center:',[factor(ser.coeff(x,i)) for i in range(3)])
s1=(1+K)*(1-K)/(K*(1-2*K)); print('I/p on the fast curve:',factor(4-kap*s1))
