"""Symbolic checks for GAUGE_IVP.md. Run: uv run --no-project --with sympy python check.py"""
import sympy as sp, itertools, random
def ok(n): print("OK",n,flush=True)
# ---------- 1. gauge 1-form of the spherical background, C-tensor orders (Section 3)
u,r,th,ph,M=sp.symbols('u r theta phi M',positive=True)
rho=sp.symbols('rho',positive=True)
X=[u,r,th,ph]
def christ(g):
    gi=g.inv()
    return [[[sp.simplify(sum(gi[k,l]*(sp.diff(g[l,i],X[j])+sp.diff(g[l,j],X[i])-sp.diff(g[i,j],X[l])) for l in range(4))/2)
              for j in range(4)] for i in range(4)] for k in range(4)], gi
G=sp.Function('G')(u,r); m=sp.Function('m')(u,r)      # G=gamma-hat, m=Hawking mass; u is t_*-like
bar=sp.Matrix([[-G**2*(1-2*m/r),-G,0,0],[-G,0,0,0],[0,0,r**2,0],[0,0,0,r**2*sp.sin(th)**2]])
g0=bar.subs({G:1,m:M}).doit()
Cb,bi=christ(bar); C0,_=christ(g0)
C=[[[sp.simplify(Cb[k][i][j]-C0[k][i][j]) for j in range(4)] for i in range(4)] for k in range(4)]
Cl=[[[sp.simplify(sum(bar[l,k]*C[k][i][j] for k in range(4))) for j in range(4)] for i in range(4)] for l in range(4)]
Ups=[sp.simplify(sum(bi[i,j]*Cl[l][i][j] for i in range(4) for j in range(4))) for l in range(4)]
m0,m1,m2,g2,g3=[sp.Function(n)(u) for n in('m0','m1','m2','g2','g3')]
prof={m:m0+m1/r+m2/r**2, G:1+g2/r**2+g3/r**3}
def order(e):
    e=sp.together(sp.simplify(e.subs(prof).doit().subs(r,1/rho)))
    if e==0: return sp.oo
    n=sp.series(e,rho,0,5).removeO()
    return min([sp.degree(t,rho) if t.has(rho) else 0 for t in sp.Add.make_args(sp.expand(n))]) if n!=0 else 5
print("  Upsilon_0 orders (du,dr,dth,dph):",[order(e) for e in Ups])
assert order(Ups[0])>=2 and order(Ups[1])>=3 and Ups[2]==0 and Ups[3]==0
# C_{l i j}: order 1 only for l=i=j=u ; frame components: divide by r for each sphere index
bad=[]
for l,i,j in itertools.product(range(4),repeat=3):
    e=Cl[l][i][j]
    if e!=0:
        s=sum(a>=2 for a in(l,i,j)); o=order(e/r**s)
        if o<2: bad.append(((l,i,j),o))
print("  frame components of C of order < 2:",bad)
assert bad==[((0,0,0),1)]
ok("1: Upsilon_0(bar g,g_M)=O(r^-2)du+O(r^-3)dr ; C has order 1 only in du^3")
# ---------- 2. spherical system in (v,r) and (u,v): structure used in Section 5
U,V=sp.symbols('U V')
R=sp.Function('R')(U,V); F=sp.Function('F')(U,V)
nu,la,ka,vp,ze,ta=sp.symbols('nu lambda kappa varpi zeta theta_s')
rr=sp.symbols('rr',positive=True)
mu=2*vp/rr
# first-order system: d_u, d_v of the symbols
du={rr:nu,vp:sp.Rational(1,2)*(1-mu)*ze**2/nu,ka:ze**2*ka/(nu*rr),ta:-ze*ka*(1-mu)/rr}
dv={rr:ka*(1-mu),vp:ta**2/(2*ka),nu:nu*2*ka*vp/rr**2,ze:-ta*nu/rr}
D=lambda e,d:sum(sp.diff(e,s)*d[s] for s in d)
lam=ka*(1-mu)
assert sp.simplify(D(lam,du)-2*nu*ka*vp/rr**2)==0
f=ze/nu   # = r Y phi, Y=d_r at constant v
assert sp.simplify(D(f,dv)+ta/rr+2*ka*vp/rr**2*f)==0
# [d_v|_u , Y] = -c Y with c=2 kappa varpi/r^2 : Y=nu^{-1}d_u -> commutator coefficient = -d_v log nu
assert sp.simplify(-dv[nu]/nu+2*ka*vp/rr**2)==0
gam=-nu/(1-mu)
assert sp.simplify(D(gam,dv)-ta**2/(rr*lam)*gam)==0
psi=sp.symbols('psi')            # psi=r phi ; d_v psi = theta+lambda phi =: p
p=sp.symbols('p'); Vp=2*nu*ka*vp/rr**3
y1=rr**2*p/lam
ev=sp.simplify(sp.diff(y1,p)*Vp*psi+sum(sp.diff(y1,s)*du[s] for s in(rr,vp,ka)))
target=nu*(2/rr)*(1-vp/(rr*(1-mu)))*y1+2*nu*vp/(rr*(1-mu))*psi
assert sp.simplify(ev-target)==0
ok("2: red-shift commutator, d_u lambda, gamma-hat, equation of y_1=r^2 lambda^{-1} d_v psi")
# metric in both gauges
dU,dV,dr_=sp.symbols('dU dV dr')
line=4*nu*ka*dU*dV
e=line.subs(dV,(dr_-nu*dU)/lam); t=2*dU
assert sp.simplify(e+gam**2*(1-mu)*t**2+2*gam*t*dr_)==0
e=line.subs(dU,(dr_-lam*dV)/nu); w=2*dV
assert sp.simplify(e+ka**2*(1-mu)*w**2-2*ka*w*dr_)==0
ok("2b: Bondi form (t_*=2u) and ingoing form (vhat=2v)")
# ---------- 3. multiplier for bounded retarded time (Section 4)
x0,x1,mm,eta,N,nn=sp.symbols('x0 x1 m eta N nu0',positive=True)
rs=sp.Function('r')(x0,x1); h=sp.Rational(1,2)*(1-2*mm/rs)
sub=lambda e:sp.simplify(e.subs({sp.Derivative(rs,x0):h,sp.Derivative(rs,x1):-h}))
a=sp.exp(-N*x1)*rs**(-eta); b=nn*a*rs
assert sub(-4*sp.diff(a,x0)-4*eta*a/rs*h)==0
assert sub(-4*sp.diff(b,x1)-(4*N*b+4*nn*(1-eta)*a*h))==0
ang=sub(-sp.diff(a/rs**2,x1)-sp.diff(b/rs**2,x0)-(N*a/rs**2-(2+eta)*a/rs**3*h+nn*(1+eta)*a/rs**2*h))
assert ang==0
assert sub(-sp.diff(a/rs,x1)-(N*a/rs-(1+eta)*a/rs**2*h))==0
ok("3: bulk terms with weight exp(-N t_*)")
# ---------- 4. T-weights: a(g)+a(g')>=0 for g+g'<=4+e+s, and slab size (Section 6)
for _ in range(20000):
    e=random.uniform(1e-3,.1); gm=random.uniform(1.55,1.95); top=3+e; s=random.uniform(0,.3)
    A=lambda g:.5-(max(g,gm)-gm)/(top-gm)
    g=random.uniform(1,top); gp=min(top,4+e+s-g)
    if gp<1: continue
    assert A(g)+A(gp)>=-1e-12
    ep=random.uniform(0,.01); x=random.uniform(gm,top)
    assert x-3+ep+A(x)<=max(gm-2.5,e-.5)+ep+1e-12
ok("4: weights for products; slab size exponent = max(gamma_- -5/2, eps-1/2)+eps'")
# ---------- 5. a boost does not preserve the class at order r^-1 (why (F) is solved in the boosted frame)
eps_=sp.symbols('epsilon')
# to first order V(S)= -S t d_t + S(1+t/r) r d_r + (1+t/r) grad S  (times 1/2); L_V of r^2 dOmega-type frame: r*domega^a -> contains d(t/r) grad^a S * r
tt=sp.symbols('t'); ca=(1+tt/r)      # angular component of V is ca*grad^a S
coef_dt=r*sp.diff(ca,tt)             # component of r*domega^a along dt after Lie derivative
assert coef_dt==1
ok("5: L_V(r domega^a) contains 1*grad^a S*dt_*, so an r^-1 trace-free term produces an r^-1 (1a) term")
