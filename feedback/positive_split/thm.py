"""Test of Theorem 2 on random matrices: |U v|<=U_+|v|, U_+e<=exp(2b)e(t), the bound of (ii), the bound of (i); optimality example of (i); inequality (d) of Theorem 3."""
import numpy as np; from scipy.linalg import expm
g=np.random.default_rng(1); nt=0
for _ in range(4000):
    n=5; P=g.random((n,n))*g.integers(0,2,(n,n)); P-=np.diag(3*g.random(n)); Q=g.random((n,n))*g.random()*.5; N=60; T=1.; d=T/N; U=expm(d*(P-Q)); Up=expm(d*(P+Q)); U0=expm(d*P); e=[np.ones(n)]; p=[np.ones(n)]
    for k in range(N): e.append(U@e[-1]); p.append(U0@p[-1])
    e=np.array(e); p=np.array(p); W=np.linalg.matrix_power
    if e.min()>0:
        q=((e@Q.T)/e).max(1); b=q.max()*T; rho=g.random(); v=rho*(2*g.random(n)-1); assert (abs(W(U,N)@v)<=rho*np.exp(2*b)*e[-1]*(1+1e-9)).all(); assert (W(Up,N)@e[0]<=np.exp(2*b)*e[-1]*(1+1e-9)).all(); nt+=1
    b=((p@Q.T)/p).max()*T; R=1+3*g.random()
    if b<1/R: u=1+(R-1)*g.random(n); M,m=u.max(),u.min(); w=W(U,N)@u; assert (w>=(m-b*M)*p[-1]*(1-1e-9)).all() and (w<=M*p[-1]*(1+1e-9)).all()
u=expm(np.array([[0,0],[-.5,0.]]))@np.array([2.,1.]); assert abs(u[1])<1e-12                 # b=1/R=1/2: positivity is lost exactly
r,h,E=g.random((3,10**5)); E=1+3*E; r1=r*E; ok=r1<1; new=h*r1/(1-r1+h*r1); assert ((new<r)==(E*(h+(1-h)*r)<1))[ok].all()
print('all tests passed;',nt,'cases for (ii)')
