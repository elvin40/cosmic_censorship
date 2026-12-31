"""Numerical check of the proof in LOCALV.md Section 4: (a) lower bounds used, over (sigma,delta,delta2); (b) smallest eigenvalue of the 3x3 form 2*C3."""
import numpy as np
g=np.random.default_rng(1);n=400000;ex=lambda:10**g.uniform(-5,1.3,n)
sg,d,d2=ex(),ex(),ex();S=np.exp(sg);T=S*np.exp(d);u=np.expm1(sg);k=S*np.expm1(d);W=2*u+k
Z=W/2+2-2/W+(W+1)/sg;M=W-2*S+4+2*(S-2)/W;P=W/2-S+2-(S-2)**2/(2*W)+(2*T+S-2)/(2*d)
print('4ZP-M^2 scaled min',((4*Z*P-M*M)/(4*Z*abs(P)+M*M)).min(),'P min',P.min(),'Z min',Z.min())
z=k*((T-1)+(2*T-1)/(2*sg));m=T*(2*T-2-S);p=T*(k+u-S)+T*(k+u+k)/(2*d)
print('pair form 4zp-m^2 scaled min',((4*z*p-m*m)/(4*z*abs(p)+m*m)).min(),'p min',p.min())
# direct random test of C3 with extremal gammas, exact formula of the text
b=g.normal(size=n);q1=g.normal(size=n)*10**g.uniform(-3,1,n);q2=g.normal(size=n)*10**g.uniform(-3,1,n);bt=b+q1;bv=bt+q2;cs=b*b/(2*sg);ct=cs+q1**2/(2*d);cv=ct+q2**2/(2*d2);ok=sg+d+d2<12
V=T*np.exp(d2);F=lambda c,b:c+b*b
C=F(cv,bv)*V*(T+S-2)+F(ct,bt)*T*(V+1-2*S)+F(cs,b)*S*(V+1-2*T)-V*T*bv*bt-V*S*bv*b+2*S*T*b*bt
A=F(cv,bv)*V*(T+S)+F(ct,bt)*T*(V+2*S)+F(cs,b)*S*(V+2*T)
print('2C3/abs terms min',(C/A)[ok].min())
