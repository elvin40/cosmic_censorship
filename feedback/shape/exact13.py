"""K=1/3 background: g=s(-ds^2+dx^2), phi=c log s, Ric=2 dphi dphi. Check h_ij=s*log(s)*H_ij(x), H a transverse traceless harmonic polynomial, solves the linearized equations; Weyl part nonzero."""
import sympy as S
s=S.symbols('s',positive=True); x,y,z,e=S.symbols('x y z e'); X=[s,x,y,z]; c=S.sqrt(3)/2
def ric1(H,f):
    g=S.diag(-s,s,s,s); h=S.zeros(4); h[1:,1:]=s*f*H; gi=g.inv(); G=lambda M,Mi:None
    Ga=[[[sum(gi[a,d]*(S.diff(g[d,b],X[k])+S.diff(g[d,k],X[b])-S.diff(g[b,k],X[d])) for d in range(4))/2 for k in range(4)] for b in range(4)] for a in range(4)]
    cd=lambda b,k,d:S.diff(h[b,k],X[d])-sum(Ga[m][d][b]*h[m,k]+Ga[m][d][k]*h[b,m] for m in range(4))
    C=[[[sum(gi[a,d]*(cd(d,b,k)+cd(d,k,b)-cd(b,k,d)) for d in range(4))/2 for k in range(4)] for b in range(4)] for a in range(4)]
    def D(a,b,k,d): return S.diff(C[a][b][k],X[d])+sum(Ga[a][d][m]*C[m][b][k]-Ga[m][d][b]*C[a][m][k]-Ga[m][d][k]*C[a][b][m] for m in range(4))
    R0=S.Matrix(4,4,lambda b,k:sum(S.diff(Ga[a][b][k],X[a])-S.diff(Ga[a][b][a],X[k]) for a in range(4))+sum(Ga[a][a][m]*Ga[m][b][k]-Ga[a][k][m]*Ga[m][b][a] for a in range(4) for m in range(4)))
    assert S.simplify(R0-S.diag(2*c**2/s**2,0,0,0))==S.zeros(4)
    return S.Matrix(4,4,lambda b,k:S.simplify(sum(D(a,b,k,a)-D(a,b,a,k) for a in range(4))))
V=[x,y,z]; hs=lambda P:S.hessian(P,V); P2=2*z**2-x**2-y**2; P3=z*(2*z**2-3*x**2-3*y**2); P4=8*z**4-24*z**2*(x**2+y**2)+3*(x**2+y**2)**2
def mag(P): h=hs(P); M=S.Matrix(3,3,lambda i,j:sum(S.LeviCivita(i,k,m)*V[k]*h[m,j] for k in range(3) for m in range(3))); return (M+M.T)/2
for n,H in (('polar 2',hs(P2)),('polar 3',hs(P3)),('polar 4',hs(P4)),('axial 2',mag(P2)),('axial 3',mag(P3))):
    tt=(S.simplify(H.trace()),[S.simplify(sum(S.diff(H[i,j],V[j]) for j in range(3))) for i in range(3)]); d=S.Poly(sum(abs(S.expand(q)) if q.is_number else q**2 for q in H),x,y,z).total_degree()
    print(n,'trace, divergence',tt,'linearized Ricci with log s:',ric1(H,S.log(s))==S.zeros(4),' static:',ric1(H,S.Integer(1))==S.zeros(4),' degree of H:',d//2)
