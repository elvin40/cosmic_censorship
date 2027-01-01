"""States with tr Q^2=tr Q^3=0 (type III, N, or O). The two conditions fix the Y-derivatives up to a choice of root, so they give two vector fields
on the 5-dimensional state space (zP,zQ,JP,JQ,s). Integrability and the quantity that replaces G of Section 1.2 are examined."""
import sys, io, contextlib, numpy as np, sympy as sp
sys.path.insert(0,'../t2_twist_2')
with contextlib.redirect_stdout(io.StringIO()): import curvature as C
v=[C.zP,C.zQ,C.JP,C.JQ,C.sw]; dz=C.dz; Q=(C.E+sp.I*C.B)
fq=sp.lambdify(v+list(dz),[Q[0,0],Q[0,1],Q[0,2],(Q[1,1]-Q[2,2])/2,Q[1,2]],'numpy')
def target(x,root):
    A,B1,B2,_,_=fq(*x,0,0,0,0); K=-(1.5*A*A+2*(B1*B1+B2*B2))/2
    # p=a+ib, m=a-ib: p m=K ; det: A(A^2/4-K)+A/2(B1^2+B2^2)+ (p conj-type) a(B1^2-B2^2)+2B1B2 b=0
    c=A*(A*A/4-K)+A/2*(B1*B1+B2*B2); bm=(B1-1j*B2)**2/2; bp=(B1+1j*B2)**2/2   # a(..)+2B1B2b = p*bm + m*bp
    # p*bm+K/p*bp+c=0
    d=np.sqrt(c*c-4*bm*bp*K+0j); p=(-c+root*d)/(2*bm); m=K/p; return (p+m)/2,(p-m)/2j
def V(x,root):
    a,b=target(x,root); q0=fq(*x,0,0,0,0); M=[]
    for i in range(4):
        e=[0]*4; e[i]=1; q=fq(*x,*e); M.append([(q[3]-q0[3]),(q[4]-q0[4])])
    M=np.array(M).T; A=np.r_[M.real,M.imag]; r=np.array([a-q0[3],b-q0[4]]); d=np.linalg.solve(A,np.r_[r.real,r.imag])
    return np.r_[d,x[4]*(x[0]*x[2]+x[1]*x[3])/2]
def U(x,root):
    d=V(x,root); zP,zQ,JP,JQ,s=x; w=s*s; X=zP-1; e=zP**2+zQ**2+JP**2+JQ**2
    return np.array([-d[2]+w/2*zP-zQ**2+JQ**2,-d[3]+w/2*zQ+X*zQ-JP*JQ,(-1+w/2)*JP-d[0],(-1+w/2)*JQ-d[1]-X*JQ+JP*zQ,s*(1-e/4+w/4)])
def Dd(f,x,u,h=1e-5): return (8*(f(x+h*u)-f(x-h*u))-(f(x+2*h*u)-f(x-2*h*u)))/(12*h)
def com(x,root):
    a,b=V(x,root),U(x,root); return Dd(lambda y:V(y,root),x,b)-Dd(lambda y:U(y,root),x,a)-(-1+x[4]**2/2)*a
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for t in range(4):
        x=np.r_[rng.normal(size=4),abs(rng.normal())+.2]
        for root in(1,-1): c=com(x,root); print(np.round(x,2),root,'commutator defect',np.round(c,6),'|V|',np.linalg.norm(V(x,root)).round(3))
