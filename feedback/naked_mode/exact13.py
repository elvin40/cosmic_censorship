"""K=1/3: closed form gamma = 8 sqrt(pi) 2^(-3L/2) G(3L/2-3/2)/(L G(3L/4)^2); lam0=1/2; c'(1/3)=9 pi/sqrt2; slope 9 pi^2/32."""
from math import gamma as G,pi,sqrt
from evans import gamma
L=[-2.2,-1.9,-1.1,-.6,-.2,.05,.2,.5,2/3,.9,1.1,4/3,1.5,2.,3.]
g,c,l0,res=gamma(1/3,L,5.,24.,8000,smooth=True)
print('lam0',l0,"slope 9pi^2/32 =",9*pi**2/32,"c' exact",9*pi/sqrt(2))
for a,b in zip(L,g):
    e=8*sqrt(pi)*2**(-1.5*a)*G(1.5*a-1.5)/(a*G(.75*a)**2); print('%.4f numeric %+.9f closed form %+.9f ratio-1 %.1e'%(a,b,e,b/e-1))
