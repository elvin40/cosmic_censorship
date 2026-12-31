from second_closed import *
ray=lambda a,b,c,u,v,P,d1,d2,pT,qT: -(u*a/d1-P*u**2/d1**2/2)*(-qT*v**2/(2*d2))
Mb=Mcl-ray(a,b,c,u,v,P,d1,d2,pT,qT)-ray(b,a,c,v,u,P,d2,d1,qT,pT)
X=sp.cancel(sp.together(Mb));n,dn=sp.fraction(X);print("den",sp.factor(dn))
for mon,co in sp.Poly(sp.expand(n),a,b,c,u,v).terms(): print("a^%d b^%d c^%d u^%d v^%d"%mon,sp.factor(co/dn))
