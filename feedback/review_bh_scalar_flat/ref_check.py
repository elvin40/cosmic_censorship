"""Independent checks for REVIEW_BH_SCALAR_FLAT.md. Run: uv run --with numpy --with sympy python ref_check.py"""
import numpy as np, sympy as sp
rng=np.random.default_rng(1)
idx=[(i,j) for i in range(4) for j in range(i,4)]
def basis(a):
    E=np.zeros((4,4)); i,j=idx[a]; E[i,j]=E[j,i]=1; return E
vec=lambda S:np.array([S[i,j] for i,j in idx])
def gauge(Gi,xi,u): s=Gi@xi; return u@s-.5*xi*np.sum(Gi*u)          # symbol of -div_g G_g up to a common factor
sy=lambda a,b:.5*(np.outer(a,b)+np.outer(b,a))
def ricci(Gi,xi,u):  # principal symbol of D_g Ric from D Ric = 1/2(-d^k d_k u + d_k d_m u^k_n + d_k d_n u^k_m - d_m d_n tr u); signs: d -> i xi
    s=Gi@xi; return .5*((xi@s)*u-np.outer(xi,u@s)-np.outer(u@s,xi)+np.outer(xi,xi)*np.sum(Gi*u))
def mat(Gi,Gpi,xi): return np.array([vec(ricci(Gi,xi,basis(a))+sy(xi,gauge(Gpi,xi,basis(a)))) for a in range(10)]).T
eta=np.diag([-1.,1,1,1])
# 1. full metric in both places: scalar. Metric g in Ric and g'=g-k in the gauge term: eigenvalues G'/2 (4 times), G/2 (6 times)
for _ in range(20):
    k=rng.normal(size=(4,4))*.05; k=k+k.T; gp=eta+.1*sy(rng.normal(size=4),rng.normal(size=4)); g=gp+k; xi=rng.normal(size=4)
    Gi,Gp=np.linalg.inv(g),np.linalg.inv(gp); n,np_=xi@Gi@xi,xi@Gp@xi
    assert np.allclose(mat(Gi,Gi,xi),n/2*np.eye(10))
    ev=np.sort(np.linalg.eigvals(mat(Gi,Gp,xi)).real); assert np.allclose(ev,np.sort([np_/2]*4+[n/2]*6),atol=1e-5)
print("1  symbol: scalar for (1.5); for (1.4) eigenvalues G'/2 x4 and G/2 x6: ok")
# 2. common null covector of g and g' : nonzero nilpotent symbol (Jordan block), so the operator is only weakly hyperbolic there
def common_null():
    # k = d chi (x)_s omega, the form of H1's h_tot; look for xi with g^{-1}(xi,xi)=g'^{-1}(xi,xi)=0
    while True:
        dchi=rng.normal(size=4); om=rng.normal(size=4); k=.05*sy(dchi,om); Gp=eta.copy(); Gi=np.linalg.inv(eta+k)
        f=lambda t,ph:np.array([-1,np.cos(t),np.sin(t)*np.cos(ph),np.sin(t)*np.sin(ph)])
        ph=rng.uniform(0,2*np.pi); ts=np.linspace(0,np.pi,2001); v=np.array([f(t,ph)@Gi@f(t,ph) for t in ts]); c=np.where(v[:-1]*v[1:]<0)[0]
        if len(c):
            a,b=ts[c[0]],ts[c[0]+1]
            for _ in range(80):
                m=(a+b)/2; a,b=(a,m) if (f(a,ph)@Gi@f(a,ph))*(f(m,ph)@Gi@f(m,ph))<=0 else (m,b)
            return Gi,Gp,f(a,ph)
for _ in range(5):
    Gi,Gp,xi=common_null(); N=mat(Gi,Gp,xi)
    assert abs(xi@Gi@xi)<1e-12 and abs(xi@Gp@xi)<1e-12 and np.linalg.norm(N)>1e-3 and np.linalg.norm(N@N)<1e-10
print("2  common null covectors exist for k = dchi (x) omega; there the symbol is nonzero and squares to zero: ok")
# 3. weights: the chain needs 2k-3/2>4 and k<b+1, so b>7/4; at iota^+ only b>3/2
b,k=sp.symbols('b k'); assert sp.solve(sp.Eq(2*(b+1)-sp.Rational(3,2),4),b)==[sp.Rational(7,4)] and sp.solve(sp.Eq(2*b+2,5),b)==[sp.Rational(3,2)]
print("3  thresholds 7/4 (Kerr face) and 3/2 (time-like infinity): ok")
# 4. linearization of Box_g f and div(T) by finite differences of closed formulas at a point: metric g=eta+A_{ij,kl}x x + B x, f quadratic+cubic
x=sp.symbols('x0:4'); ep=sp.symbols('ep'); R=lambda:sp.Rational(int(rng.integers(-3,4)),7)
def fld(c0): return c0+sum(R()*xi for xi in x)+sum(R()*xi*xj for xi in x for xj in x)
def symm(c): 
    M=sp.zeros(4,4)
    for i,j in idx: M[i,j]=M[j,i]=fld(c[i,j])
    return M
g=symm(sp.diag(-1,1,1,1)); u=symm(sp.zeros(4,4)); ph=fld(0)
z={xi:0 for xi in x}
def box(g,f): 
    d=sp.sqrt(-g.det()); gi=g.inv(); return -sum(sp.diff(d*gi[i,j]*sp.diff(f,x[j]),x[i]) for i in range(4) for j in range(4))/d
def chris(g):
    gi=g.subs(z).inv(); return [[[sum(gi[l,s]*(sp.diff(g[s,m],x[n])+sp.diff(g[s,n],x[m])-sp.diff(g[m,n],x[s])) for s in range(4)).subs(z)/2 for n in range(4)] for m in range(4)] for l in range(4)]
G=chris(g); gi=g.subs(z).inv(); r4=range(4)
Du=lambda a,m,n:(sp.diff(u[m,n],x[a])).subs(z)-sum(G[s][a][m]*u[s,n].subs(z)+G[s][a][n]*u[m,s].subs(z) for s in r4)
Hf=lambda m,n:sp.diff(ph,x[m],x[n]).subs(z)-sum(G[s][m][n]*sp.diff(ph,x[s]).subs(z) for s in r4)
boxat=lambda g:-sum(g.subs(z).inv()[m,n]*(sp.diff(ph,x[m],x[n]).subs(z)-sum(chris(g)[s][m][n]*sp.diff(ph,x[s]).subs(z) for s in r4)) for m in r4 for n in r4)
h=sp.Rational(1,10**6); num=(boxat(g+h*u)-boxat(g-h*u))/(2*h)
u0=u.subs(z); up=gi*u0*gi; dph=[sp.diff(ph,x[s]).subs(z) for s in r4]
form=sum(up[m,n]*Hf(m,n) for m in r4 for n in r4)+sum(gi[a,m]*Du(a,m,n)*gi[n,s]*dph[s] for a in r4 for m in r4 for n in r4 for s in r4)-sp.Rational(1,2)*sum(gi[a,m]*Du(n,a,m)*gi[n,s]*dph[s] for a in r4 for m in r4 for n in r4 for s in r4)
assert abs(float(num-form))<1e-7*(1+abs(float(form))); print("4  linearization of Box_g in g, formula (1.8): ok")
# 5. exact Schwarzschild region {u<=u*} contains r>=M on late slices: Kruskal U=(1-r/2M)e^{r/2M}/V with V=e^{v/4M}
M=1.; assert all((1-M/(2*M))*np.exp(.5)/np.exp(v/4)<1e-2 for v in (20,30,60)); print("5  spheres r=M have U -> 0 as v -> infinity: ok")
