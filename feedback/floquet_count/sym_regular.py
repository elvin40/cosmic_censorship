"""Exact algebra. (1) Equation for V = dm at fixed (r,phi): div(rho grad V) = U rho V, rho=1/(r^2 D), U=-r^2 d_r(B/r)|_phi. No division by A.
(2) Bondi identity r^2[f,f'] = Z[X,X'] + d_r([f,n]/e), f=dphi, n=dm, e=phi_u/g, X=f-n/(r^2 A), Z=r^2A^2/e^2, [a,b]=a1 b2-a2 b1."""
import sympy as sp
r,p,ep=sp.symbols('r phi epsilon'); m=sp.Function('m')(r,p); V=sp.Function('V')(r,p)
def ops(m):
    N=1-2*m/r;A=m.diff(p)/r**2;B=-2*m.diff(r)/r**2;D=A**2-N*B
    return N,A,B,D,2*D*m.diff(r,p)+m.diff(p)*D.diff(r)-2*m.diff(r)*D.diff(p)
N,A,B,D,EQ=ops(m); L=sp.diff(ops(m+ep*V)[4],ep).subs(ep,0).doit()
rho=1/(r**2*D); s=sp.sqrt(D); U=-r**2*sp.diff(B/r,r); M=m.diff(p)
div=s*((rho/s*(N*V.diff(r)+A*V.diff(p))).diff(r)+(rho/s*(A*V.diff(r)+B*V.diff(p))).diff(p))
mrr=sp.Symbol('Q')
def jet(x):
    x=x.doit()
    for n in (3,2,1):
        for i in range(n+1):
            for f,nm in ((m,'m'),(V,'V')):
                d=f
                if i: d=d.diff(r,i)
                if n-i: d=d.diff(p,n-i)
                x=x.subs(d,sp.Symbol('%s_%d%d'%(nm,i,n-i)))
    return x.subs(m,sp.Symbol('m0')).subs(V,sp.Symbol('V0'))
eq=jet(EQ); q=sp.Symbol('m_20'); sol=sp.solve(eq,q)[0]
import random
def num(k):                                  # exact rational test at random jets, on shell
    d1=jet(L); d2=jet(div-U*rho*V); sy=sorted((d1.free_symbols|d2.free_symbols|sol.free_symbols)-{q},key=str); random.seed(k); out=[]
    for _ in range(6):
        v={z:sp.Rational(random.randint(-9,9)*2+1,7) for z in sy}; v[r]=sp.Rational(random.randint(3,9),2); v[q]=sol.subs(v); out.append(sp.nsimplify(sp.simplify(d1.subs(v)/d2.subs(v)/jet(2*D*r**2*A).subs(v))))
    return out
print('L / [2 r^2 A D (div(rho grad V)-U rho V)] at 6 random on-shell jets:',num(1))
# (2)
R=sp.Symbol('r',positive=True); F=[sp.Function('f%d'%i)(R) for i in (1,2)]; n=[sp.Function('n%d'%i)(R) for i in (1,2)]; ph=sp.Function('ph')(R); NN=sp.Function('N')(R); e=sp.Function('e')(R)
Np=(1-NN)/R-NN*R*ph.diff(R)**2; AA=NN*ph.diff(R)-e
br=lambda a,b:a[0]*b[1]-a[1]*b[0]
X=[F[i]-n[i]/(R**2*AA) for i in (0,1)]; ZZ=R**2*AA**2/e**2
np_=[-R*ph.diff(R)**2*n[i]+R**2*NN*ph.diff(R)*F[i].diff(R) for i in (0,1)]
# wave equation in Bondi form: 2 phi_ur + 2 phi_u/r = (r^2 gb phi_r)_r/r^2, gb=N g, g'/g=r phi_r^2, phi_u=g e
epr=(2*NN*ph.diff(R)/R+Np*ph.diff(R)+NN*R*ph.diff(R)**3+NN*ph.diff(R,2))/2-e/R-R*ph.diff(R)**2*e
expr=R**2*br(F,[f.diff(R) for f in F])-ZZ*br(X,[x.diff(R) for x in X])-(br(F,n)/e).diff(R)
expr=expr.doit().subs({n[0].diff(R):np_[0],n[1].diff(R):np_[1]}).subs(e.diff(R),epr).subs(NN.diff(R),Np)
print('Bondi symplectic identity, difference:',sp.simplify(expr))
