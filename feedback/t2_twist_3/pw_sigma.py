"""The states (4.2) of the exact plane wave in the variables (sigma,s); inverse map; invariant w0 on g=0; eta-flow."""
import sympy as sp
O,e=sp.symbols('omega eta',positive=True); d=1-16*e**2*O**4; q=1+4*e**2*O**2   # c=1
zP=2*(1+16*e**2*O**4)/d/q; zQ=-4*e*O*(1-4*O**2)/d/q; JP=16*e*O**2/d/q; JQ=4*O*(1-4*e**2*O**2)/d/q; w=16*O**2*q/d
Zp=zP+JP+sp.I*(zQ+JQ); Zmb=zP-JP-sp.I*(zQ-JQ)
sig2=sp.factor(sp.simplify(-Zmb/Zp)); P2=sp.simplify((Zp*Zmb-Zp-Zmb)/Zp)   # = s sigma
print('s*sigma =',sp.factor(P2)); re,im=[sp.factor(sp.simplify(t)) for t in sp.expand(P2.rewrite(sp.Add),complex=True).as_real_imag()]
print('s u =',re,'  s v =',im,'  s^2 =',sp.factor(w)); r=sp.simplify((re**2+im**2)/w); print('|sigma|^2 =',sp.factor(r),'  g =',sp.simplify(re-r+1))
u,v,s=sp.symbols('u v s'); print('v^2 =',sp.factor(sp.simplify(im**2/w)),' u^2=',sp.factor(sp.simplify(re**2/w)))
rat=sp.factor(sp.simplify(im**2)); print('(s v)^2 =',rat)
