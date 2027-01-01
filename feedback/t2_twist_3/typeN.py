"""Type N states: Q=E+iB has Q^2=0. Then Q_ab=Q_ta Q_tb/Q_tt on the orbit, which fixes all Y-derivatives of (z,J).
So type N solutions are integral surfaces of two vector fields on the 5-dimensional state space. The script finds the integrability set numerically."""
import sys, io, contextlib, numpy as np, sympy as sp
sys.path.insert(0,'../t2_twist_2')
with contextlib.redirect_stdout(io.StringIO()): import curvature as C
v=sp.Matrix([C.zP,C.zQ,C.JP,C.JQ,C.sw]); zP,zQ,JP,JQ,s=v; dz=C.dz
Q=(C.E+sp.I*C.B).applyfunc(sp.expand); A,B1,B2=Q[0,0],Q[0,1],Q[0,2]
ce=sp.expand(B1**2+B2**2+A**2); print('constraint B1^2+B2^2+A^2 contains derivatives:',any(ce.has(d) for d in dz))
g=sp.Matrix([sp.re(ce.subs({}).expand(complex=True)) if 0 else sp.expand((ce+ce.subs(sp.I,-sp.I))/2), sp.expand((ce-ce.subs(sp.I,-sp.I))/(2*sp.I))])
e1=sp.expand(Q[1,1]*A-B1**2); e2=sp.expand(Q[1,2]*A-B1*B2); cj=lambda f:f.subs(sp.I,-sp.I)
L=[sp.expand((e+cj(e))/2) for e in(e1,e2)]+[sp.expand((e-cj(e))/(2*sp.I)) for e in(e1,e2)]
M=sp.Matrix(L).jacobian(dz); rhs=-sp.Matrix(L).subs({d:0 for d in dz}); print('det of the linear system for the derivatives:',sp.factor(M.det()))
fM,fr,fg=[sp.lambdify(list(v),m,'numpy') for m in(M,rhs,g)]
def V(x): d=np.linalg.solve(fM(*x),fr(*x)[:,0]); return np.r_[d,x[4]*(x[0]*x[2]+x[1]*x[3])/2]
def U(x):
    d=V(x); zP,zQ,JP,JQ,s=x; w=s*s; X=zP-1; e=zP**2+zQ**2+JP**2+JQ**2
    return np.array([-d[2]+w/2*zP-zQ**2+JQ**2,-d[3]+w/2*zQ+X*zQ-JP*JQ,(-1+w/2)*JP-d[0],(-1+w/2)*JQ-d[1]-X*JQ+JP*zQ,s*(1-e/4+w/4)])
def Dd(f,x,u,h=1e-20): return np.imag(f(x+1j*h*u))/h
G=lambda x:fg(*x)[:,0]
def cons(x):  # first-order integrability
    a,b=V(x),U(x); return np.r_[G(x),Dd(G,x,a),Dd(G,x,b),Dd(V,x,b)-Dd(U,x,a)-(-1+x[4]**2/2)*a]
def jac(f,x,h=1e-6): return np.array([(f(x+h*e)-f(x-h*e))/(2*h) for e in np.eye(5)]).T
def pw(w0,eta):  # state (4.2), c=1
    o=np.sqrt(w0)/4; e=eta; d=(1-4*e*o*o)*(1+4*e*o*o); q=1+4*e*e*o*o
    return np.array([2*(1+16*e*e*o**4)/d/q,-4*e*o*(1-4*o*o)/d/q,16*e*o*o/d/q,-4*o*(4*e*e*o*o-1)/d/q,np.sqrt(16*o*o*q/d)])
x=pw(.2,.7); print('plane wave residual',abs(cons(x)).max(),' rank of the Jacobian there (kernel dimension 5-rank):',np.linalg.svd(jac(cons,x),compute_uv=0).round(4))
rng=np.random.default_rng(0); sols=[]; n=3000
for k in range(n):
    x=rng.normal(size=5)*rng.choice([.5,1.5,4.]); lam=1e-2
    try:
        r=cons(x)
        for it in range(200):
            J=jac(cons,x); dx=np.linalg.solve(J.T@J+lam*np.diag(np.diag(J.T@J)+1e-12),-J.T@r); rn=cons(x+dx)
            if np.linalg.norm(rn)<np.linalg.norm(r): x=x+dx; r=rn; lam=max(lam/5,1e-14)
            else: lam*=4
            if np.linalg.norm(r)<1e-12 or lam>1e12: break
        Af=(x[0]-1)**2+x[1]**2-x[2]**2-x[3]**2-1
        if np.linalg.norm(r)<1e-10 and np.linalg.norm(x)<1e3: sols.append(x)
    except np.linalg.LinAlgError: pass
sols=np.array(sols); print('starts',n,'solutions',len(sols))
# distance to the plane-wave family, modulo sign symmetries (reflections theta->-theta, x->-x)
def dist(x):
    best=9.,None
    o2=None
    y=np.abs(x); W0=np.linspace(1e-4,1.5,60)**2; 
    for w0 in W0:
        o=np.sqrt(w0)/4; em=1/(4*o*o)
        for eta in np.r_[np.linspace(0,1,40)*min(em*.999,1e3),np.geomspace(1e-2,1e3,40)]:
            d=np.linalg.norm(np.abs(pw(w0,eta))-y)
            if d<best[0]: best=d,(w0,eta)
    p=np.array(best[1])
    f=lambda p:np.abs(pw(abs(p[0]),p[1]))-y
    for it in range(60):
        r=f(p); J=np.array([(f(p+h)-f(p-h))/2e-7 for h in np.eye(2)*1e-7]).T; dp=np.linalg.lstsq(J,-r,rcond=None)[0]; t=1.
        while t>1e-6 and not np.linalg.norm(f(p+t*dp))<np.linalg.norm(r): t/=2
        if t<=1e-6: break
        p=p+t*dp
    return np.linalg.norm(f(p)),p
small=[x for x in sols if abs(x[4])<1e-5]; big=[x for x in sols if abs(x[4])>=1e-5]
print('solutions with w=0:',len(small),' with w>0:',len(big))
bad=0
for i,x in enumerate(big[:150]):
    d,p=dist(x); sv=np.linalg.svd(jac(cons,x),compute_uv=0); ok=d<1e-6; bad+=not ok
    if i<8 or (not ok and bad<25): print(np.round(x,5),'distance to (4.2):',f'{d:.1e}','w0,eta',np.round(p,4),'kernel dim',int((sv<1e-5).sum()),'|U|,|V|',np.linalg.norm(U(x)).round(4),np.linalg.norm(V(x)).round(4))
print('tested',min(150,len(big)),'not in the family:',bad)
