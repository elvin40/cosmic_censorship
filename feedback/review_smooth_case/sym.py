"""Independent symbolic checks: background, linearized equations on phi=const slices, convexity, k-family membership, claim 6 identity."""
import sympy as sp
e,r,th,eps=sp.symbols('eta r theta epsilon',real=True); X=[e,r,th,sp.Symbol('ph')]
def ricci(g):
    gi=g.inv(); G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
    return sp.Matrix(4,4,lambda b,c:sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4)))
a2=-e; phi=-sp.sqrt(3)/2*sp.log(-e)
g0=sp.diag(-a2,a2,a2*r**2,a2*r**2*sp.sin(th)**2); T=sp.zeros(4); T[0,0]=2*sp.diff(phi,e)**2
print('background Ric-2dphi dphi =',sp.simplify(ricci(g0)-T).tolist())
R=sp.sqrt(a2)*r; mu=1-(-sp.diff(R,e)**2+sp.diff(R,r)**2)/a2; print('mu =',sp.simplify(mu))
# linear perturbation, delta phi=0
n,b,Z=[sp.Function(q)(e,r) for q in ('n','b','Z')]
g=sp.Matrix([[-a2*(1+2*eps*n),a2*eps*b,0,0],[a2*eps*b,a2*(1+2*eps*Z),0,0],[0,0,a2*(1+2*eps*Z)*r**2,0],[0,0,0,a2*(1+2*eps*Z)*r**2*sp.sin(th)**2]])
# first-order inverse is enough
h1=sp.diff(g,eps); gi=g0.inv()-eps*g0.inv()*h1*g0.inv()
G=[[[0]*4 for _ in range(4)] for _ in range(4)]
lin=lambda q:sum(sp.diff(q,eps,j).subs(eps,0)*eps**j for j in (0,1))
for A in range(4):
    for B in range(4):
        for C in range(4): G[A][B][C]=sp.expand(lin(sum(gi[A,d]*(sp.diff(g[d,B],X[C])+sp.diff(g[d,C],X[B])-sp.diff(g[B,C],X[d])) for d in range(4))/2))
def Ri(B,C): return sp.simplify(sp.diff(sum(sp.diff(G[A][B][C],X[A])-sp.diff(G[A][B][A],X[C])+sum(G[A][A][d]*G[d][B][C]-G[A][C][d]*G[d][B][A] for d in range(4)) for A in range(4)),eps).subs(eps,0))
E01,E00,E11,E22=Ri(0,1),Ri(0,0),Ri(1,1),Ri(2,2)
print('R01 =',E01)                     # momentum constraint
nn=2*e*sp.diff(Z,e)                    # H=a'/a=1/(2 eta): n=Z_eta/H
print('R01 with n=2 eta Z_eta :',sp.simplify(E01.subs(n,nn).doit()))
# Hamiltonian constraint: Einstein G_00 with phi fixed.  Combine: delta(R_mn-2dphi dphi) all vanish. solve divergence of b
q=[sp.expand(z.subs(n,nn).doit()) for z in (E00,E11,E22)]
D=sp.Function('D')(e,r)                # D = b_r+2b/r
br=D-2*b/r
def sub(z): 
    z=z.subs(sp.diff(b,e,r),sp.diff(br,e)).subs(sp.diff(b,r,r),sp.diff(br,r)).subs(sp.diff(b,r),br); return sp.simplify(z)
q=[sub(z) for z in q]; print('E00,E11,E22 in terms of D:'); [print('  ',z) for z in q]
# trace-type combination that is the Hamiltonian constraint: E00+E11+2 E22/r^2 (background conformally flat); algebraic in D
ham=sp.simplify(q[0]+q[1]+2*q[2]/r**2); print('Hamiltonian:',ham); Ds=sp.solve(ham,D); print('D =',Ds)
wave=sp.diff(Z,e,2)+sp.diff(Z,e)/e-sp.diff(Z,r,2)-2*sp.diff(Z,r)/r
Zee=sp.solve(wave,sp.diff(Z,e,2))[0]
for nm,z in zip(('E00','E11','E22'),q):
    y=sp.simplify(z.subs(D,Ds[0]).doit()); print(nm,'=',sp.factor(y)); 
# convexity, one-sided data on u=const
s=sp.symbols('s',positive=True); hh=-sp.log(1-s)+s/(1-sp.Rational(3,2)*s); Rr=sp.diff(s*sp.sqrt(1-s),s)
h1=sp.simplify(sp.diff(hh,s)/Rr);h2=sp.simplify(sp.diff(h1,s)/Rr)
print('h_R-claimed',sp.simplify(h1-2*(9*s**2-16*s+8)/(sp.sqrt(1-s)*(2-3*s)**3)),' h_RR-claimed',sp.simplify(h2-2*(96-256*s+240*s**2-81*s**3)/((1-s)*(2-3*s)**5)))
print('at cone h_R,h_RR (x sqrt3/2):',h1.subs(s,sp.Rational(1,2)),h2.subs(s,sp.Rational(1,2)),' poles only at s=2/3 (trapped sphere: r=2|eta|)')
# k-family membership: z=-t; t = ratio (v-type label)/(u-type label). H=th phi/th r at fixed u-type slices; use w=kH and p=-rho; check I=0
w,p,K=sp.symbols('w p K',positive=True); kap=K/(1-K)
wd=kap*(1-w)+p*w*(w**2/K+2*w-1); pd=-p-p**2*(1+2*w+w**2/K)
I=2*w*(1+w)*p-kap*(1-w); Id=sp.diff(I,w)*wd+sp.diff(I,p)*pd; p0=kap*(1-w)/(2*w*(1+w))
print("I' on I=0 minus claimed:",sp.simplify(Id.subs(p,p0)+kap*(1-2*kap)*(1-w)*(1+2*w)/(1+w)**2))
# FRW: slice u: |eta|=1-s, phi=-(sqrt3/2)log(1-s), R=s sqrt(1-s); H=dphi/dlogR ; w=H/sqrt3 ; rho=dlogR/dlog|z|
Hf=sp.simplify((sp.sqrt(3)/2/(1-s))/(sp.diff(sp.log(s*sp.sqrt(1-s)),s))); wf=sp.simplify(Hf/sp.sqrt(3)); print('w(s) =',wf)
pf=sp.simplify(p0.subs(K,sp.Rational(1,3)).subs(w,wf)); # check d w/dl / d p /dl consistent along FRW
print('FRW solves system:',sp.simplify(sp.diff(pf,s)*wd.subs(K,sp.Rational(1,3)).subs({p:pf,w:wf})-sp.diff(wf,s)*pd.subs(K,sp.Rational(1,3)).subs({p:pf,w:wf})),' p(s)=',pf)
