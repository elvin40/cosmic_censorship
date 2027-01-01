"""Checks for CSIGMA_ATTACK.md. Run: ../.venv/bin/python checks.py"""
import numpy as np
rng=np.random.default_rng(1); eta=np.diag([-1.,1,1,1])
sym=[(a,b) for a in range(4) for b in range(a,4)]
def S(v):
    M=np.zeros((4,4))
    for x,(a,b) in zip(v,sym): M[a,b]=M[b,a]=x
    return M
def curv(p,h):  # linearized Riemann symbol, up to a constant
    t=np.einsum('a,d,bc->abcd',p,p,h); u=t-t.transpose(1,0,2,3); return u-u.transpose(0,1,3,2)
nul=lambda A:A.shape[1]-np.linalg.matrix_rank(A,tol=1e-9)
n=rng.normal(size=3); n/=np.linalg.norm(n); pu=np.r_[1,n]*1.7; p=eta@pu   # p_a null
print('1. kernel of h -> p^h^p on symmetric tensors (expected 4, gauge):',
      nul(np.array([curv(p,S(e)).ravel() for e in np.eye(10)]).T))
# algebraic curvature tensors: project random tensors, take a basis
B=[]
for _ in range(40):
    X=rng.normal(size=(4,)*4); X=X-X.transpose(1,0,2,3); X=X-X.transpose(0,1,3,2); X=X+X.transpose(2,3,0,1)
    X=X-(X+X.transpose(0,2,3,1)+X.transpose(0,3,1,2))/3; B.append(X.ravel())
U,s,V=np.linalg.svd(np.array(B)); B=V[:(s>1e-9).sum()].reshape(-1,4,4,4,4)
def rel(W):
    t=np.einsum('e,abcd->eabcd',p,W); c=t+t.transpose(1,2,0,3,4)+t.transpose(2,0,1,3,4)
    return c.ravel(),np.einsum('a,abcd->bcd',pu,W).ravel(),np.einsum('ac,abcd->bd',eta,W).ravel()
R=[rel(W) for W in B]
print('   dim algebraic curvature tensors:',len(B),
 '| p^W=0:',nul(np.array([r[0] for r in R]).T),'| and p.W=0:',nul(np.array([np.r_[r[0],r[1]] for r in R]).T),
 '| and trace 0 (expected 2):',nul(np.array([np.r_[r[0],r[1],r[2]] for r in R]).T))
# temporal gauge: h-p.Y has no u-component and equals -W(u,.,u,.)/w^2 up to the constant of curv
h=S(rng.normal(size=10)); w=-p[0]; u=np.array([1.,0,0,0])
# (h - p_a Y_b - p_b Y_a) u^b = 0
A=np.zeros((4,4)); 
for b in range(4): Y=np.eye(4)[b]; A[:,b]=(np.outer(p,Y)+np.outer(Y,p))@u
Y=np.linalg.solve(A,h@u); h1=h-np.outer(p,Y)-np.outer(Y,p)
W=curv(p,h); E=np.einsum('b,d,abcd->ac',u,u,W)
c=(E*h1).sum()/(h1*h1).sum()
print('   temporal gauge remainder proportional to W(u,.,u,.): error %.1e, factor/w^2 = %.3f'%(abs(E-c*h1).max(),c/w**2))

print('2. Kasner, parallel transport along a null geodesic toward t=0, orthonormal frame')
def kas(uu): D=1+uu+uu*uu; return np.array([-uu,1+uu,uu+uu*uu])/D
def run(pk,ct,T=12.,N=24000):
    # s=t, tau=-log t. frame components; connection: nabla_i e_0 = H_i e_i, H_i=p_i/t
    def P(t): q=ct*t**(-pk); return np.r_[np.sqrt((q*q).sum()),q]   # frequency and spatial momentum
    q=P(1.); m=q[1:]/q[0]; a=np.cross(m,rng.normal(size=3)); a/=np.linalg.norm(a); b=np.cross(m,a)
    lb=np.r_[1,-m]/2/q[0]
    v=np.array([np.r_[0,a],np.r_[0,b],lb]);
    def rhs(tau,v):
        t=np.exp(-tau); q=P(t); m=-q/q[0]*np.array([1,1,1,1]); # direction of motion for decreasing t: dt=-t dtau
        # curve x'(t): k^0=-w (toward t=0), k^i=q_i ; dv^0/dlam=-H_i k^i v^i ; dv^i/dlam=-H_i k^i v^0 ; dtau/dlam=w/t
        H=pk/t; f=-(H*q[1:])/(q[0]/t)
        return np.c_[(f*v[:,1:]).sum(1),f*v[:,:1]]
    d=T/N; tau=0.
    for _ in range(N):
        k1=rhs(tau,v);k2=rhs(tau+d/2,v+d/2*k1);k3=rhs(tau+d/2,v+d/2*k2);k4=rhs(tau+d,v+d*k3)
        v=v+d/6*(k1+2*k2+2*k3+k4); tau+=d
    return P(1.),P(np.exp(-T)),v
for uu,ct in [(1,[.3,.5,.7]),(1,[1e-9,.5,.7]),(1.618,[.3,.5,.7]),(3,[.3,.5,.7])]:
    pk=kas(uu); T=12.
    P0,P1,v=run(pk,np.array(ct),T); k=np.r_[-P1[0],P1[1:]]; kl=eta@k
    e1,e2,lb=v; prod=np.array([[x@eta@y for y in (k,e1,e2,lb)] for x in (k,e1,e2,lb)])
    hp=np.outer(eta@e1,eta@e1)-np.outer(eta@e2,eta@e2); hg=np.outer(eta@lb,eta@lb)
    W=curv(kl,hp); sh=np.log
    print(' u=%.3f p3=%.4f kappa(window)=%.4f | |W|/w^2: %.6f (expected %.6f) | growth rate of gauge-type component: %.4f, 2kappa=%.4f'%(
      uu,pk[2],np.log(P1[0]/P0[0])/T,np.sqrt((W*W).sum())/P1[0]**2,np.sqrt(32.), np.log(np.sqrt((hg*hg).sum())/(.5/P0[0]**2))/T,2*np.log(P1[0]/P0[0])/T))

print('3. Orders: necessary and now sufficient k_c=1/2+1/(1-kappa), earlier sufficient k*')
ks=lambda k:(.5+1/(1-k),.5+(1+2*abs(k))/(1-k))
for nme,k in [('Kasner u=1, g_eps',2/3),('Kasner golden',kas((1+5**.5)/2)[2]),('Kasner u=3',kas(3.)[2]),('Kasner u=10',kas(10.)[2]),
  ('F(1,0.3)',.6800),('F(2), c/c*=0.6',.7019),('F(1), c/c*=0.9',.7824),('F(1), c/c*=0.999',.9673),
  ('echoing 1',.386),('echoing 2',.661),('echoing 3',.768),('echoing 4',.825),('echoing 5',.859)]:
    a,b=ks(k); print('  %-18s kappa=%.4f sigma_c=%.3f k_c=%.3f k*=%.3f'%(nme,k,a-2,a,b))
print('4. Plane waves beta=(eps/nu) sin(nu u): mean flux of beta_u^2 = eps^2/2, curvature ~ eps*nu')
for nu in (10,1e3,1e5):
    print('   nu=%g eps=%.3g flux=%.2e curvature=%.2e'%(nu,nu**-.5,.5/nu,nu**.5))
