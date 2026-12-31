"""Symbolic checks for BH_SCALAR_V3.md (sympy). Double-null: g=-W du dv+r^2 dS, W=Omega^2."""
import sympy as sp
u,v,L=sp.symbols('u v Lambda',real=True); d=sp.diff
r,W,f=[sp.Function(n)(u,v) for n in ('r','W','phi')]
eq={d(r,u,v):-W/(4*r)*(1-L*r**2)-d(r,u)*d(r,v)/r, d(f,u,v):-(d(r,u)*d(f,v)+d(r,v)*d(f,u))/r,
    d(r,v,2):d(r,v)*d(W,v)/W-r*d(f,v)**2, d(r,u,2):d(r,u)*d(W,u)/W-r*d(f,u)**2}
S=sp.Symbol
sym={d(r,u):S('ru'),d(r,v):S('rv'),d(f,u):S('fu'),d(f,v):S('fv'),d(W,u):S('Wu'),d(W,v):S('Wv'),W:S('W'),r:S('r'),f:S('f')}
def on(e):
    e=sp.expand(e.doit()).subs(eq).doit().subs(eq)
    for k in sorted(sym,key=lambda k:-sp.count_ops(k)-10*k.is_Derivative): e=e.subs(k,sym[k])
    return sp.simplify(e)
def ok(n,e): assert on(e)==0,(n,on(e)); print('ok ',n)
F=-4*d(r,u)*d(r,v)/W; w=r/2*(1-L*r**2/3-F); a=(1-L*r**2)/r
k=W/(-4*d(r,u)); g=W/(4*d(r,v)); z=d(f,u)/d(r,u); x=d(f,v)/d(r,v)
A=lambda q:d(q,u)/d(r,u); B=lambda q:d(q,v)/d(r,v); T=lambda q:d(q,v); D=lambda q:d(q,u)
om,oh=d(f,v),d(f,u); be=d(r,v); bh=d(r,u)
# section 4.2
ok('w_v=-2r^2 r_u phi_v^2/W',d(w,v)+2*r**2*bh*om**2/W); ok('w_u=-2r^2 r_v phi_u^2/W',d(w,u)+2*r**2*be*oh**2/W)
ok('w_v=r^2 phi_v^2/(2k)',d(w,v)-r**2*om**2/(2*k)); ok('w_u=-r^2 phi_u^2/(2g)',d(w,u)+r**2*oh**2/(2*g))
ok('Raychaudhuri v',d(be/W,v)+r*om**2/W); ok('Raychaudhuri u',d(bh/W,u)+r*oh**2/W)
ok('rectangle identity d_u d_v(r^2/2)=-(W/4)(1-L r^2)',d(r**2/2,u,v)+W*(1-L*r**2)/4)
ok('(r phi)_uv=(r_uv/r) r phi',d(r*f,u,v)-d(r,u,v)*f)
ok('current',d(r**2*om,u)+d(r**2*oh,v))
ok('d_v(r r_u)=k a r r_u',d(r*bh,v)-k*a*r*bh); ok('d_u(r r_v)=-g a r r_v',d(r*be,u)+g*a*r*be)
# inner chart: d_r=A, T=d_v at fixed u
ok('A k=r k zeta^2',A(k)-r*k*z**2); ok('A w',A(w)-r**2*F*z**2/2); ok('A(r om)=-beta zeta',A(r*om)+be*z)
ok('beta=k F',be-k*F); ok('A beta=k(2w/r^2-2Lr/3)',A(be)-k*(2*w/r**2-2*L*r/3)); ok('T zeta',T(z)+om/r+k*a*z)
# outer chart: d_r=B, D=d_u at fixed v
ok('B g=r g xi^2',B(g)-r*g*x**2); ok('B w',B(w)-r**2*F*x**2/2); ok('B(r oh)=-betahat xi',B(r*oh)+bh*x)
ok('betahat=-g F',bh+g*F); ok('B betahat=-g(2w/r^2-2Lr/3)',B(bh)+g*(2*w/r**2-2*L*r/3)); ok('D xi',D(x)+oh/r-g*a*x)
# overlap
ok('B zeta',B(z)+x/r+a/F*z); ok('A xi',A(x)+z/r+a/F*x)
h=sp.Function('h')(u,v); c=A(B(h))-B(A(h))-(a/F-1/r)*(A(h)-B(h))
hs={d(h,u,v):S('huv'),d(h,u):S('hu'),d(h,v):S('hv')}
ce=sp.expand(c.doit()).subs(eq); 
for q in hs: ce=ce.subs(q,hs[q])
ok('[A,B]=(a/F-1/r)(A-B)',ce)
# metric in charts: du=(dr-r_v dv)/r_u ; dv=(dr-r_u du)/r_v
dr,dv,du=sp.symbols('dr dv du')
ok('inner metric',-W*(dr-be*dv)/bh*dv-(-4*k**2*F*dv**2+4*k*dv*dr)); ok('outer metric',-W*(dr-bh*du)/be*du-(-4*g**2*F*du**2-4*g*du*dr))
# root identity F=0 => F'=a
R,M=sp.symbols('R M',positive=True); FM=1-2*M/R-L*R**2/3
assert sp.simplify(d(FM,R).subs(M,sp.solve(FM,M)[0])-(1-L*R**2)/R)==0; print('ok  F_M=0 => F_M\'=a')
# slice data (Lemma 3.1)
R=sp.symbols('r',positive=True); m,kT,p,q=[sp.Function(n)(R) for n in ('m','kT','p','pi')]
y=R*kT; x2=1-2*m/R-L*R**2/3+y**2; mp=R**2*((x2*d(p,R)**2+q**2)/2-y*d(p,R)*q); ks=kT+R*d(kT,R)+R*q*d(p,R)
Rs=2*(1-x2)/R**2-2*d(x2,R)/R; tr=ks+2*kT
assert sp.simplify((Rs-ks**2-2*kT**2+tr**2-2*L-2*q**2-2*x2*d(p,R)**2).subs(d(m,R),mp))==0
assert sp.simplify(-2*d(kT,R)+2*(ks-kT)/R-2*q*d(p,R))==0; print('ok  constraints')
# Nash-Moser exponents: p=16.5, 16<p<=17, then p -> 2p-15
from fractions import Fraction as Q
pos=lambda t:max(t,0)
P=Q(33,2)
for s in [Q(n,2) for n in range(20,49)]:
    assert s+3-20<=s-P and s+15-2*P<=s-P and pos(s+6-P)-7<=s-P and pos(s+6-P)+25-2*P<=s-P
    assert 20-2*P+pos(s+2-P)<=s+12-2*P
for _ in range(20):
    for s in [Q(n,2) for n in range(20,400)]:
        assert pos(s+6-P)+25-2*P<=s+15-2*P and pos(s+2-P)<=s-8
    P=2*P-15
print('ok  Nash-Moser exponents; p after 20 steps',float(P))
