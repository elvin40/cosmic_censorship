import sympy as sp
K,w,s=sp.symbols('K w s',positive=True); q=1-K; p=s/q; Q=1+2*w+w*w/K
ds=q*(-p-p*p*Q); dw=K/q*(1-w)+p*w*(w*w/K+2*w-1); d=lambda F:sp.diff(F,w)*dw+sp.diff(F,s)*ds
n=2*K**3*(1-w)+K*s*(K**2+6*K*w**2-4*K*w+2*w**3-w**2)-2*s**2*w*(K**2+2*K*w**2+w**3)
D=sp.expand(sp.cancel(d(n)*K*q)); print('deg s',sp.degree(D,s))
quo,rem=sp.div(sp.Poly(D,s),sp.Poly(n,s)); rem=sp.factor(rem.as_expr()); print('K q n\' mod n =',rem); print('quotient',sp.factor(quo.as_expr()))
r=sp.Poly(sp.numer(sp.together(rem)),s); print([sp.factor(c) for c in r.all_coeffs()]); print('den',sp.factor(sp.denom(sp.together(rem))))
A,B=r.all_coeffs(); print('resultant(n,rem):',sp.factor(sp.resultant(n,sp.numer(sp.together(rem)),s)))
k=sp.symbols('k',positive=True); R=sp.numer(sp.together(rem))
print('n at w=k: roots',sp.simplify(n.subs({K:k**2,w:k,s:2*k**2/(3*k+1)})),sp.simplify(n.subs({K:k**2,w:k,s:(k-1)/2})),'| rem there:',sp.factor(R.subs({K:k**2,w:k}).subs(s,2*k**2/(3*k+1))),'|',sp.factor(R.subs({K:k**2,w:k}).subs(s,(k-1)/2)))
T=4*K**4-10*K**3*w**2+24*K**3*w+2*K**3+12*K**2*w**4-32*K**2*w**3+43*K**2*w**2+26*K*w**5-36*K*w**4+24*K*w**3+12*w**6-12*w**5+3*w**4
print('T by powers of K:',[sp.factor(c) for c in sp.Poly(T,K).all_coeffs()])
import random
for _ in range(5):
    v={K:sp.Rational(random.randint(1,999),1000),w:sp.Rational(random.randint(1,999),1000)}; s1=max(sp.Poly(n.subs(v),s).nroots()); print('sample sign of n\' at positive root',float(sp.sign(rem.subs(v).subs(s,s1))))
