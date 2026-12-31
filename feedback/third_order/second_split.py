"""E = M - delta_1 F2 - delta_2 F1: subtract the first-order formula evaluated at the ACTUAL point and direction of the ray."""
from second_closed import *
def dF(qT,d2,v,e2v1,qv1): return -qT*(v*e2v1/d2-v**2*qv1/d2**2/2)
def shift(a,b,c,u,v,P,d1,d2,pT,qT):     # variation of F2 under wave 1: phase i q.x1, direction v1-f1 L
    F2=-qT*v**2/(2*d2); f1=-pT*u**2/(2*d1)
    ph=-(u*a/d1-P*u**2/d1**2/2)*F2
    return ph+dF(qT,d2,v,-(u*c-b*u**2/d1/2),-(u*a-P*u**2/d1/2))-f1*F2
E=Mcl-shift(a,b,c,u,v,P,d1,d2,pT,qT)-shift(b,a,c,v,u,P,d2,d1,qT,pT)
if __name__=="__main__":
    sub={a:P*(G1+U),b:P*(G2+V),c:P*(e+G2*U+G1*V+U*V),u:d1*U,v:d2*V}
    X=sp.cancel(sp.together(E.subs(sub,simultaneous=True)))
    n,dn=sp.fraction(X); print("denominator",sp.factor(dn))
    for mon,co in sp.Poly(sp.expand(n),G1,G2,e,U,V).terms(): print("G1^%d G2^%d e^%d U^%d V^%d"%mon,sp.factor(co/dn))
    # TT form
    X=sp.cancel(sp.together(E)); n,dn=sp.fraction(X); print("TT denominator",sp.factor(dn))
    for mon,co in sp.Poly(sp.expand(n),a,b,c,u,v).terms(): print("a^%d b^%d c^%d u^%d v^%d"%mon,sp.factor(co/dn))
