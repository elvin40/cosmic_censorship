"""Symbolic checks for BH_SCALAR.md. Run: python check.py"""
import sympy as sp
def geom(g,x):
    n=len(x); gi=g.inv().applyfunc(sp.simplify)
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],x[c])+sp.diff(g[d,c],x[b])-sp.diff(g[b,c],x[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    return gi,G
def ricci(G,x):
    n=len(x)
    return sp.Matrix(n,n,lambda b,c: sum(sp.diff(G[a][b][c],x[a])-sp.diff(G[a][b][a],x[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n)))
def dalembert(f,gi,G,x): # nabla^mu nabla_mu f
    n=len(x); return sum(gi[m,k]*(sp.diff(f,x[m],x[k])-sum(G[a][m][k]*sp.diff(f,x[a]) for a in range(n))) for m in range(n) for k in range(n))

# 1. SdS, signature (+,-,-,-): Ric + Lambda g = 0; coordinates regular across one horizon; flux of a t*-linear mode.
t,r,th,ph=x=sp.symbols('t r theta phi',real=True); M,L=sp.symbols('M Lambda',positive=True)
mu=1-2*M/r-L*r**2/3; F=sp.Function('F')(r)   # t = t* + int F, metric mu dt^2 - dr^2/mu - r^2 dS
c=sp.symbols('s') # c = +1 or -1 : F = c/mu near a horizon
def met(F):
    return sp.Matrix([[mu,mu*F,0,0],[mu*F,mu*F**2-1/mu,0,0],[0,0,-r**2,0],[0,0,0,-r**2*sp.sin(th)**2]])
g=met(F); gi,G=geom(g,x)
R=(ricci(G,x)+L*g).applyfunc(sp.simplify); assert R==sp.zeros(4,4); print('1a Ric+Lambda g=0 : ok')
C=sp.symbols('C'); f0=sp.Function('f0')(r)
w=sp.simplify(dalembert(C*t+f0,gi,G,x)*r**2)
flux=-r**2*mu*sp.diff(f0,r)+r**2*mu*F*C
assert sp.simplify(w-sp.diff(flux,r))==0 ; print('1b r^2 box(C t*+f0) = d/dr[-r^2 mu f0\' + r^2 (mu F) C] : ok; mu F = +-1 at the horizons with opposite signs, so C=0')

# 2. constraint propagation: delta_g G_g (2 dphi dphi) = 2 (Box phi) dphi, Box=-nabla^2, delta=-div. Check on a non-trivial metric.
a,b=[sp.Function(n)(t,r) for n in ('a','b')]; phi=sp.Function('phi')(t,r,th)
g2=sp.diag(sp.exp(a),-sp.exp(b),-r**2,-r**2*sp.sin(th)**2); gi2,G2=geom(g2,x)
d=[sp.diff(phi,y) for y in x]; T=sp.Matrix(4,4,lambda m,n:2*d[m]*d[n]); tr=sum(gi2[m,n]*T[m,n] for m in range(4) for n in range(4))
S=T-tr*g2/2
def delta(S,nu):
    return -sum(gi2[m,k]*(sp.diff(S[m,nu],x[k])-sum(G2[e][k][m]*S[e,nu]+G2[e][k][nu]*S[m,e] for e in range(4))) for m in range(4) for k in range(4))
Box=-dalembert(phi,gi2,G2,x)
assert all(sp.simplify(delta(S,n)-2*Box*d[n])==0 for n in range(4)); print('2  delta_g G_g(2 dphi dphi) = 2 (Box_g phi) dphi : ok')

# 3. Null infinity (Minkowski leading order, signature -+++), x0=t+r, x1=t-r, g=-dx0 dx1+r^2 slashed g.
#    linearization of nabla^mu nabla_mu phi in the direction u: leading r^{-1} terms with phi=r^{-1}F(x1,omega)
x0,x1=sp.symbols('x0 x1',real=True); y=[x0,x1,th,ph]; rr=(x0-x1)/2; e=sp.symbols('e')
comp={}
base=sp.Matrix([[0,-sp.Rational(1,2),0,0],[-sp.Rational(1,2),0,0,0],[0,0,rr**2,0],[0,0,0,rr**2*sp.sin(th)**2]])
Fn=sp.Function('F')(x1,th); ph0=Fn/rr
names={'00':(0,0),'01':(0,1),'11':(1,1),'02':(0,2),'12':(1,2),'22':(2,2)}
gi0,G0=geom(base,y)
def lin(u): # -u^{mn} nabla_m nabla_n phi - (div u - 1/2 d tr u)^n d_n phi
    n=4; up=gi0*u*gi0
    H=sp.Matrix(n,n,lambda m,k: sp.diff(ph0,y[m],y[k])-sum(G0[q][m][k]*sp.diff(ph0,y[q]) for q in range(n)))
    tru=sum(gi0[m,k]*u[m,k] for m in range(n) for k in range(n))
    dv=[sum(gi0[m,k]*(sp.diff(u[m,nu],y[k])-sum(G0[q][k][m]*u[q,nu]+G0[q][k][nu]*u[m,q] for q in range(n))) for m in range(n) for k in range(n))-sp.diff(tru,y[nu])/2 for nu in range(n)]
    dph=[sum(gi0[m,k]*sp.diff(ph0,y[k]) for k in range(n)) for m in range(n)]
    return -sum(up[m,k]*H[m,k] for m in range(n) for k in range(n))-sum(dv[m]*dph[m] for m in range(n))
R_=sp.symbols('R',positive=True)
for nme,(i,j) in names.items():
    U=sp.Function('U')(x0,x1,th); s={'00':1,'01':1,'11':1,'02':rr,'12':rr,'22':rr**2}[nme]
    u=sp.zeros(4,4); u[i,j]=s*U; u[j,i]=s*U
    ex=lin(u).doit()
    # replace derivatives by symbols, then take the limit r -> oo at fixed x1 of r*(...) (a rational function of r)
    sub={}
    for der in sorted(ex.atoms(sp.Derivative),key=lambda q:-q.derivative_count):
        sub[der]=sp.Symbol(der.expr.func.__name__+'_'+''.join(str(v)*int(k) for v,k in der.variable_count))
    sub2={U:sp.Symbol('U'),Fn:sp.Symbol('F')}
    q=sp.symbols('q',positive=True)
    ex2=sp.together(sp.expand(ex.subs(sub).subs(sub2).subs(x0,x1+2/q)/q))
    print('3  coefficient of r^-1 from u_%s :'%nme,sp.factor(sp.simplify(ex2).subs(q,0)))
# 4. double null, spherical, Lambda; signature (-+++), g=-Om^2 du dv + r^2 dS: vv and uv/sphere components of Ric = Lambda g + 2 dphi dphi
u_,v_=sp.symbols('u v',real=True); r_=sp.Function('r')(u_,v_); Om=sp.Function('Om')(u_,v_); z=[u_,v_,th,ph]
g4=sp.Matrix([[0,-Om**2/2,0,0],[-Om**2/2,0,0,0],[0,0,r_**2,0],[0,0,0,r_**2*sp.sin(th)**2]]); gi4,G4=geom(g4,z); R4=ricci(G4,z)
assert sp.simplify(R4[1,1]+2*Om**2/r_*sp.diff(sp.diff(r_,v_)/Om**2,v_))==0
assert sp.simplify(R4[2,2]-(1+4/Om**2*sp.diff(r_*sp.diff(r_,u_),v_)))==0
print('4  R_vv = -(2 Om^2/r) d_v(r_v/Om^2);  R_thth = 1+(4/Om^2) d_v(r r_u) : ok, so d_v(r r_u) = -(Om^2/4)(1-Lambda r^2) and d_v(r_v/Om^2) = -(r/Om^2) phi_v^2')
