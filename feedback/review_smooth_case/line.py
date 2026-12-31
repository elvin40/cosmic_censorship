import sympy as sp
r,X,k=sp.symbols('rho X k',real=True); q=1-k**2
rd=((1-(k+q*X)**2)*r-q*X*X*(1-q*r))/q-r*r; Xd=X/q-2*r*X-k*r/q
Ld=sp.factor(sp.simplify((rd+k*Xd).subs(r,sp.Rational(1,2)-k*X))); print("L' on L=0:",Ld)
# same system from (rho,H): check by substitution
H=X/r;P=k+q*r*H;S=q*H*H*r*(1-q*r); r1=r*((1-P*P-S)/q-r);H1=-r*H-k/q+H*(P*P+S)/q
print('system check',sp.simplify(r1-rd),sp.simplify(r1*H+r*H1-Xd))
