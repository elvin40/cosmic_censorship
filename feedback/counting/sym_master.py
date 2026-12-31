"""PROOF SCRIPT (exact algebra). m(r,phi); N=1-2m/r, A=<dr,dphi>=m_phi/r^2, B=<dphi,dphi>=-2 m_r/r^2, D=A^2-N B.
Field equation EQ: 2 D m_rphi + m_phi D_r - 2 m_r D_phi = 0.  Claim: for W=m_phi X the linearized equation is
 (2 A^2 r^2) * (1/(S Z)) d_a( S Z g^{ab} d_b X ) = 0 (mod EQ), S=1/sqrt(D), Z=r^2 A^2/D."""
import sympy as sp
r,p,e=sp.symbols('r phi epsilon'); m=sp.Function('m')(r,p); X=sp.Function('X')(r,p)
def ops(m):
    N=1-2*m/r;A=m.diff(p)/r**2;B=-2*m.diff(r)/r**2;D=A**2-N*B
    return N,A,B,D,2*D*m.diff(r,p)+m.diff(p)*D.diff(r)-2*m.diff(r)*D.diff(p)
N,A,B,D,EQ=ops(m)
wave=sp.simplify((A*r**2/sp.sqrt(D)).diff(r)+(r**2*B/sp.sqrt(D)).diff(p)); print('scalar wave eq = -EQ/(2 D^(3/2)):',sp.simplify(wave+EQ/(2*D**sp.Rational(3,2))+0)==0, sp.simplify(wave/EQ*D**sp.Rational(3,2)))
L=sp.diff(ops(m+e*m.diff(p)*X)[4],e).subs(e,0).doit()
Z=r**2*A**2/D; SZ=Z/sp.sqrt(D)
M=((SZ*(N*X.diff(r)+A*X.diff(p))).diff(r)+(SZ*(A*X.diff(r)+B*X.diff(p))).diff(p))/SZ*2*A**2*r**2
sy=dict(zip(['a%d%d'%(i,j) for i in range(4) for j in range(4-i)],[None]*10))
def jet(x):
    s=x.doit()
    for n in (3,2,1):
        for i in range(n+1):
            for f,nm in ((m,'m'),(X,'X')):
                d=f
                for _ in range(i): d=d.diff(r)
                for _ in range(n-i): d=d.diff(p)
                s=s.subs(d,sp.Symbol('%s_%d%d'%(nm,i,n-i)))
    return s.subs(m,sp.Symbol('m0')).subs(X,sp.Symbol('X0'))
eq=jet(EQ); mrr=sp.Symbol('m_20'); sol=sp.solve(eq,mrr)[0]
dif=jet(L-X*EQ.diff(p)-M); print('L - X d_phi EQ - M  modulo EQ =',sp.simplify(sp.together(dif.subs(mrr,sol))))
