from weakrate import *
# frequency at which the smallest rate of f=cos(wx) is zero; and the finite-data kernel identity on a random smooth sample
F=lambda w:1-abs(Q(1j*w,1j*w))/re(Q(1j*w,-1j*w))
print("omega*",nstr(findroot(F,(mpf('2.0'),mpf('2.1')),solver='secant',tol=1e-10),10))
for w in (1,2,3): print(w,"c0",nstr(re(Q(1j*w,-1j*w)),12),"w^2/(1+w^2)",nstr(mpf(w)**2/(1+w*w),12))
import numpy as np
f=lambda s:np.sin(5*s)+s**3; V=1.3
def K2(V,n=1500):
    x,w=np.polynomial.legendre.leggauss(n); x=(x+1)*V/2; w=w*V/2; a,b=np.meshgrid(x,x); W=np.outer(w,w)
    return .25*np.sum(W*((V-np.minimum(a,b))**-2-V**-2)*(f(a)-f(b))**2)
d=1e-3; lhs=(K2(V+d)-K2(V-d))/2/d
x,w=np.polynomial.legendre.leggauss(400); X=(x+1)*V/2; W=w*V/2
fp=lambda s:5*np.cos(5*s)+3*s**2
ker=0.
for y,u in zip(X,W):
    s=y+(x+1)*(V-y)/2; ker+=u*fp(y)/(V-y)**2*np.sum(w*(V-y)/2*fp(s)*(s-y))
# finite data: K2 = K_eternal(constant extension) - mean (h-h0)^2 + (hbar-h0)^2/2
c=lambda V:(lambda X,W:-(W@(f(X)-f(0))**2)/V+.5*((W@(f(X)-f(0)))/V)**2)((x+1)*V/2,w*V/2)
print("dK2/dV finite data",lhs,"kernel + end term",ker+(c(V+d)-c(V-d))/2/d)
