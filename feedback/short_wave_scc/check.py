# Small checks for SHORT_WAVE_SCC.md. Floating point and sympy; no error bounds.
import numpy as np, sympy as sp
rng=np.random.default_rng(1)
eta=np.diag([-1.,1,1,1])
# (1) cross term of two linear waves: 2 R1.R2 = 2 a1 a2 (xi1.xi2)^2 (e1:e2), and R.R=0
def riem(x,e):  # second-derivative part of Riem for h = e cos(x.X), up to the phase factor
    T=np.einsum('a,c,bd->abcd',x,x,e)
    return .5*(T-T.transpose(1,0,2,3)-T.transpose(0,1,3,2)+T.transpose(1,0,3,2))
def dot(A,B): return np.einsum('abcd,ae,bf,cg,dh,efgh',A,eta,eta,eta,eta,B)
for _ in range(3):
    n1,n2=[v/np.linalg.norm(v) for v in rng.normal(size=(2,3))]; w1,w2=rng.uniform(1,3,2)
    x1,x2=w1*np.r_[-1,n1],w2*np.r_[-1,n2]
    E1=np.cross(n1,n2); E1/=np.linalg.norm(E1)
    es=[]
    for n in (n1,n2):
        E2=np.cross(n,E1); c,s=np.cos(rng.uniform(0,6)),.7
        es.append(np.pad(c*(np.outer(E1,E1)-np.outer(E2,E2))+s*(np.outer(E1,E2)+np.outer(E2,E1)),((1,0),(1,0))))
    # gauge in which both polarizations are orthogonal to xi1 and xi2: e -> e + xi.beta
    def fix(e,x,y):
        q=x@eta@y; b=-(e@eta@y)/q; c=(y@eta@e@eta@y)/(2*q*q)
        v=b+c*x; return e+np.outer(x,v)+np.outer(v,x)
    f1,f2=fix(es[0],x1,x2),fix(es[1],x2,x1)
    R1,R2=riem(x1,es[0]),riem(x2,es[1]); pr=x1@eta@x2
    print('(1) R1.R2 %.6f  (xi1.xi2)^2 e1:e2 %.6f  R1.R1 %.1e  |div| %.1e'%(dot(R1,R2),pr**2*np.einsum('ab,ac,bd,cd',f1,eta,eta,f2),dot(R1,R1),abs(f1@eta@x2).max()))
# (2) focusing in R^3: u=(F(t+r)-F(t-r))/r, F=lam^3 chi(s/lam); data at t=-1, focus at t=0
s,r,t,l=sp.symbols('s r t l'); chi=sp.sin(s)*sp.exp(-s**2)
F=lambda a:l**3*chi.subs(s,a/l)
u=(F(t+r)-F(t-r))/r
f=[sp.lambdify((r,t,l),sp.diff(u,r,j),'numpy') for j in range(3)]
c3=float(sp.diff(chi,s,3).subs(s,0))*2
for L in (.1,.03,.01,.003):
    R=1+np.linspace(-8,8,20001)*L
    m=[abs(g(R,-1.,L)).max() for g in f]
    print('(2) lam %.3f  sup|u|,|u_r|,|u_rr| at t=-1: %.2e %.2e %.2e   u_tt at focus %.3f'%(L,*m,c3))
# (3) Misner type horizon g=2dtdx-t dx^2 (t<0 side by x->-x, here t>0 null line 2dt=t dx), p_x conserved
t0,px,T=1.,1.,[1e-1,1e-2,1e-3]
for te in T:
    # xdot=-2p/t, tdot=-p  (geodesic with conserved p=g(d_x,xdot)); regular frame energy ~|xdot|+|tdot|
    w=lambda t:2*px/t+px
    print('(3) t=%.0e frequency ratio %.4g  ratio*t %.4f'%(te,w(te)/w(t0),te*w(te)/w(t0)))
x,tt,p=sp.symbols('x t p'); xd,td=-2*p/tt,-p
print('(3) null:',sp.simplify(2*td*xd-tt*xd**2),' p_x:',sp.simplify(td-tt*xd),' d/ds(t-equation):',sp.simplify(sp.diff(xd,tt)*td-(-xd**2/2)))
# (4) T^2 class: exponents of exp(int ...) in Gamma+Gamma-/N^4 and (xi+.xi-)^2/R
w=sp.symbols('w'); print('(4) 2(w/2-1)+1/2-(w-3/2) =',sp.simplify(2*(w/2-1)+sp.Rational(1,2)-(w-sp.Rational(3,2))))
# (5) compactly supported TT tensors: |xi|^4 * projector is polynomial, nonzero
k=sp.symbols('k1:4'); K=sp.Matrix(k); q=K.dot(K); P=q*sp.eye(3)-K*K.T; S=sp.Matrix(3,3,lambda i,j:int(i==j==0))
H=(P*S*P-P*(P*S).trace()/2).applyfunc(sp.expand)
print('(5) trace',sp.expand(H.trace()),' div',list((H*K).applyfunc(sp.expand)),' value at (1,2,3)',list(H.subs(dict(zip(k,(1,2,3))))))
