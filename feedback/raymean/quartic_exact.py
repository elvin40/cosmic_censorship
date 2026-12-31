"""Exact check for <A4> >= 13/20 K2^2: (1) <A4>=W4+K2^2/2-1/2 int E^2 on polynomial data (sympy, W4 from W4_PROOF.md 2.5; <A4> from the third-order ray profile); (2) mu<=1 and kappa=3/10 in cert_one_field.json; verify_exact.py is run separately."""
import json
from sympy import *
u,w,D,r,v=symbols('u w D r v',positive=True)
def A4(h):
    H=integrate(h,v);H2=integrate(expand(h*h),v);F=lambda G,a,b:G.subs(v,b)-G.subs(v,a)
    m=cancel(F(H,u,w)/(w-u));q=cancel((F(H2,u,w)/(w-u)-m**2)/(w-u))        # q=(w-u)^-2 int (h-m)^2
    # <A4>=2 int (1-r) Z1 Z3 dr/r ; psi3(D)=int_0^D du int_D^1 dw q (h(D)-m)
    psi=integrate(expand(integrate(expand(cancel(q*(h.subs(v,D)-m))),(w,D,1))),(u,0,D));p=expand(psi.subs(D,1-r))
    h1=h.subs(v,1-r);Z1=cancel(h1-integrate(expand(h1),(r,0,r))/r);
    Z3=cancel(diff(p,r)-p/r)
    A2=integrate(expand(cancel(Z1**2/r)),(r,0,r));K2=integrate(expand(A2),(r,0,1))
    a4=2*integrate(expand(cancel((1-r)*Z1*Z3/r)),(r,0,1));var=integrate(expand(A2**2),(r,0,1))-K2**2
    M=cancel(F(H,u,1)/(1-u));P0=expand(cancel(F(H2,u,1)-(1-u)*M**2));E2=integrate(expand(cancel(P0**2/(1-u)**2)),(u,0,1))
    return a4,K2,var,E2
W4={v:Rational(37,17280),v**2:Rational(4073,729000)}
for h,W in W4.items():
    a,K,var,E=A4(h);print(h,'<A4>=',a,'K2=',K,'Var A2=',var,'int E^2=',E,'ratio',N(a/K**2));assert simplify(var-E)==0 and simplify(a-(W+K**2/2-E/2))==0
C=json.load(open('../w4_proof/cert_one_field.json'));mu=Rational(C['mu']);k=Rational(C['kappa']);print('mu',mu,'kappa',k);assert mu<=1 and k==Rational(3,10)
C=json.load(open('../w4_proof/cert_two_fields.json'));assert Rational(C['mu'])<=1;print('two fields mu',C['mu'],'kappa',C['kappa'])
print('constant one field',Rational(1,2)+k/2)
