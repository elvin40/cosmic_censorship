"""Independent checks for CSIGMA_NEAR Theorem 3 and the direct proof of (H1) for F(eps,c)."""
import sys,numpy as np,sympy as sp
sys.path.insert(0,'../exact')
from special import metric
r,x,y,s=X=sp.symbols('r x y s',real=True);e,c,l=sp.symbols('e c l',real=True)
S=e*(x**2+y**2)+c*(x**2-y**2);M=sp.diag(e+c,e-c);J=sp.Matrix([[0,-1],[1,0]]);v=sp.Matrix([x,y])
gi=metric(S,e).inv().applyfunc(sp.simplify);D=r**2+S**2
# D g^-1(df,df), f=r-x^T A x, equals -4(r - x^T A x + x^T Delta x), Delta=A+eM-(A+JM)^T(A+JM)
a1,a2,a3=sp.symbols('a1:4',real=True);A=sp.Matrix([[a1,a2],[a2,a3]]);f=r-(v.T*A*v)[0]
df=sp.Matrix([sp.diff(f,t) for t in X]);lhs=sp.simplify(D*(df.T*gi*df)[0])
De=A+e*M-(A+J*M).T*(A+J*M);print('time-function identity:',sp.expand(lhs+4*(f+(v.T*De*v)[0]))==0)
# K-weights r 2/3, x 1/3, s 4/3 give a homothety
g=metric(S,e);w=dict(zip(X,[sp.Rational(2,3),sp.Rational(1,3),sp.Rational(1,3),sp.Rational(4,3)]))
L=sp.Matrix(4,4,lambda i,j:sum(w[t]*t*sp.diff(g[i,j],t) for t in X)+(w[X[i]]+w[X[j]])*g[i,j]-2*g[i,j]);print('L_K g=2g:',sp.simplify(L)==sp.zeros(4,4))
# reduced equations: x''=(2e/l)J x'+l^-2 (e-J)M x from H=(|p-prW|^2-4F pr^2)/2, pr=-1/(2l)
p1,p2,pr=sp.symbols('p1 p2 pr',real=True);W=2*J*M*v;P=sp.Matrix([p1,p2]);F=r+e*S;H=((P-pr*W).dot(P-pr*W)-4*F*pr**2)/2
xd=P-pr*W;z=[x,y,r,p1,p2,pr];fl=[xd[0],xd[1],sp.diff(H,pr),-sp.diff(H,x),-sp.diff(H,y),-sp.diff(H,r)]
xdd=sp.Matrix([sum(sp.diff(q,a)*b for a,b in zip(z,fl)) for q in xd]);k=-1/(2*l)
print('linear system (3.4):',sp.simplify((xdd-(2*e/l*J*xd+(e*sp.eye(2)-J)*M*v/l**2)).subs(pr,k))==sp.zeros(2,1))
mu,n=sp.symbols('mu n');poly=sp.expand((mu*(mu-1)*sp.eye(2)-2*e*mu*J-(e*sp.eye(2)-J)*M).det().subs(mu,n+sp.Rational(1,2)))
tgt=n**4-(sp.Rational(1,2)-2*e**2)*n**2+(sp.Rational(1,4)+e**2)**2-c**2*(1+e**2);print('(3.2):',sp.expand(poly-tgt)==0, sp.expand(poly-tgt))
# A+- from Fam Thm 1: spectrum of C+-, G>0, over the whole range c<c*
Jn=np.array([[0,-1.],[1,0]]);rng=np.random.default_rng(0);bad=0;worst=9
for _ in range(20000):
    ep=rng.choice([rng.uniform(.01,.5),rng.uniform(.5,6)]);cs=(ep/np.hypot(1,ep) if ep>=.5 else (ep*ep+.25)/np.hypot(1,ep));cc=cs*rng.choice([rng.uniform(0,1),1-10**rng.uniform(-4,-1)])
    q=np.roots([-1,1-4*ep**2,4*ep**2-4*cc**2*(1+ep**2)]);kk=np.sqrt(max(q.real));Mn=np.diag([ep+cc,ep-cc])
    def Am(k): 
        b=cc*(ep-1j)/(k-2j*ep);return (1+k)/2*np.eye(2)+b.real*np.diag([1,-1])+(b.imag-cc)*np.array([[0,1],[1,0]])
    Ap,An=Am(kk),Am(-kk);Cp,Cn=Ap+Jn@Mn,An+Jn@Mn
    res=max(abs(Cp.T@Cp-Ap-ep*Mn).max(),abs(Cn.T@Cn-An-ep*Mn).max());G=np.linalg.eigvalsh(Ap-An).min()
    rp,rn=np.linalg.eigvals(Cp).real.min(),np.linalg.eigvals(Cn).real.max()
    B=(Ap+An)/2;Dl=np.linalg.eigvalsh(B+ep*Mn-(B+Jn@Mn).T@(B+Jn@Mn)).min()
    bad+=not(res<1e-9*(1+ep**2) and G>0 and rp>.5 and rn<.5 and Dl>0)
print('20000 parameters c<c*: failures of [A+- null, G>0, Re spec C+>1/2>Re spec C-, midpoint slice spacelike]:',bad)
