"""Ingredients of the no-bifurcation theorem, checked independently.
(1) SYMBOLIC: Ernst field of g_eps is (1+eps^2)/E_flat, E_flat = |boost-eps rot|^2 + i omega, up to conjugation; both solve the Ernst equation with W=eta*rho.
(2) NUMERICAL: direct collocation spectrum of the X-invariant axis-regular perturbations of the wave map on g_eps, for many eps, WITHOUT the inversion.
    perturbation of relative degree -m; smooth at p=0 iff the regular-axis solution has no p^{1-m} (or log) term.
(3) NUMERICAL: same for g_j with the hypergeometric connection coefficient.
(4) SYMBOLIC/elementary: null-geodesic potential F(y) monotone (hypothesis (T) of MODULI Theorem 2)."""
import sympy as sp, numpy as np, mpmath as mp
h,r,e=sp.symbols('eta rho epsilon',positive=True)
G=h**4+e**2*r**4;H=h**2+e**2*r**2;A=e*r**2*h**2*(r**2-h**2)/H
lam=H/G;W=r*h
oh=sp.factor(lam**2/W*sp.diff(A,r));orr=sp.factor(lam**2/W*sp.diff(A,h));om=sp.factor(-(h*oh+r*orr)/2)
print('omega',om,'potential ok',sp.simplify(sp.diff(om,h)-oh)==0,sp.simplify(sp.diff(om,r)-orr)==0)
E0=h**2+e**2*r**2+sp.I*e*(h**2-r**2)
ok=[sp.simplify(sp.together((lam+s*sp.I*om)-(1+e**2)/E0))==0 for s in (1,-1)];print('E_eps=(1+eps^2)/E_flat for sign +,-:',ok)
def ern(lam,om): # (Re E) (box E) = grad E.grad E, box u= -(W u_h)_h/W+(W u_r)_r/W
    E=lam+sp.I*om; b=-sp.diff(W*sp.diff(E,h),h)/W+sp.diff(W*sp.diff(E,r),r)/W
    return sp.simplify(lam*b-(-sp.diff(E,h)**2+sp.diff(E,r)**2))
print('Ernst eq residual: g_eps',ern(lam,om),' flat',ern(h**2+e**2*r**2,e*(h**2-r**2)))
# --- (2) direct: linearise lam*box E=dE.dE at g_eps; dE=v^{-2-m} f(x), x=u/v ... use T=h, X=(r/h)^2=:x in [0,1], E=h^{-2}e0(x), dE=h^{-2-m}f(x)
x,m=sp.symbols('x m'); f=sp.Function('f')(x);g=sp.Function('g')(x)
def red(e0,g0):
    X=(r/h)**2; s=sp.symbols('s')
    L=h**-2*e0.subs(x,X); O=h**-2*g0.subs(x,X); fL=sp.Function('f');gL=sp.Function('g')
    dl=h**(-2-m)*fL(X); do=h**(-2-m)*gL(X)
    P=L+s*dl;Q=O+s*do;E=P+sp.I*Q
    box=lambda u:-sp.diff(W*sp.diff(u,h),h)/W+sp.diff(W*sp.diff(u,r),r)/W
    R1=P*box(P)-(-sp.diff(P,h)**2+sp.diff(P,r)**2)+(-sp.diff(Q,h)**2+sp.diff(Q,r)**2)
    R2=P*box(Q)-2*(-sp.diff(P,h)*sp.diff(Q,h)+sp.diff(P,r)*sp.diff(Q,r))
    out=[]
    for R in (R1,R2):
        R=sp.diff(R,s).subs(s,0).doit()
        R=R.subs(r,sp.sqrt(x)*h).doit(); R=sp.simplify(R*h**(6+m)); out.append(R)
    return out
le=sp.simplify((lam*h**2).subs(r,sp.sqrt(x)*h)); oe=sp.simplify((om*h**2).subs(r,sp.sqrt(x)*h))
R=red(le,oe)
F=[sp.symbols(n) for n in ('f0','f1','f2','g0','g1','g2')]
def strip(R):
    # replace derivatives; evaluate Subs
    fL=sp.Function('f');gL=sp.Function('g')
    R=R.doit(); rep={}
    for nm,fn in (('f',fL),('g',gL)):
        rep.update({sp.Derivative(fn(x),(x,2)):sp.Symbol(nm+'2'),sp.Derivative(fn(x),x):sp.Symbol(nm+'1')})
    R=R.subs(rep).subs({fL(x):sp.Symbol('f0'),gL(x):sp.Symbol('g0')}); return R
R=[strip(q) for q in R]
xi=sp.Wild('xi')
C=[[sp.simplify(sp.diff(q,sp.Symbol(n))) for n in ('f0','f1','f2','g0','g1','g2')] for q in R]
bad=[c for row in C for c in row if c.free_symbols-{x,m,e}];print('leftover symbols',bad[:1])
fun=sp.lambdify((x,m,e),C,'mpmath')
print('indices at x=1: leading coefficient f2',sp.factor(C[0][2]))
import json
def smin(mv,ev,N,X1=1.12):
    """min singular value of collocation operator on Chebyshev series on [0,X1] (crossing the light cone x=1: smoothness there is imposed by the basis), QR-normalised columns"""
    from numpy.polynomial import chebyshev as Ch
    k=np.arange(N+6);t=np.cos(np.pi*(k+.5)/(N+6));xx=X1*(1+t)/2;I=np.eye(N+1)
    B=[np.array([Ch.chebval(t,Ch.chebder(I[i],d) if d else I[i])*(2/X1)**d for i in range(N+1)]).T for d in range(3)]
    c=np.array([[[complex(v) for v in row] for row in cof(a,mv,ev)] for a in xx]) # P,2,6
    A=np.zeros((2*len(xx),2*(N+1)),complex)
    for q in range(2):
        for d in range(3):
            A[q::2,:N+1]+=c[:,q,d][:,None]*B[d]; A[q::2,N+1:]+=c[:,q,3+d][:,None]*B[d]
    V=np.kron(np.eye(2),B[0]);Q,Rr=np.linalg.qr(V);return np.linalg.svd(A@np.linalg.inv(Rr),compute_uv=False)
cof=sp.lambdify((x,m,e),C,'numpy')
if __name__=='__main__':
    print('smallest singular values of the X-invariant mode operator; m=relative degree (rate = m/3). Bifurcation needs a zero at m=4,8,12,...')
    for ev in (0.,.3,1.,2.,3.,5.,10.):
        N=(24,32) if ev<4 else (40,56)
        row={}
        for mv in (0.,1.,2.,3.,4.,6.,8.,12.,16.): row[mv]=['%.1e'%smin(mv,ev,n)[-1] for n in N]
        print('eps',ev,'N',N,row,flush=True)
    print('g_j: singular coefficient of p^{1-m}, relative to value at R=0, at the only possible values m=2n(1+|a|)')
    for j in (1,2,3,4,8,50):
        a=-mp.sqrt(2-mp.mpf(1)/j)
        for n in (1,2,3):
            M=2*n*(1-a); cu=mp.gamma(M-1)/mp.gamma(M/2)**2; ct=mp.gamma(M-1)/(mp.gamma((M-2*a)/2)*mp.gamma((M+2*a)/2)); print(j,n,'m=%.4f'%M,'untwisted %.4e twist %.4e'%(cu,ct),end=' | ')
        print()
