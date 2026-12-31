"""Pointwise algebra of Section 4.5 (flat frozen metric, signature -+++, T = d_t).
(1) Q(W,W') = 2 w w w w <E,E'> for two waves with the same null covector.
(2) V(h):Q(W2,W3) on triples of null momenta: size against the angle of p1 and p2 (the numerator).
(3) the denominator 2 p1.p2 = p3^2-p1^2-p2^2 and |numerator|/|p1.p2| for exact and near-null triples."""
import numpy as np, itertools
rng=np.random.default_rng(1); eta=np.diag([-1.,1,1,1]); T=np.array([1.,0,0,0])
eps=np.zeros((4,)*4)
for p in itertools.permutations(range(4)): eps[p]=round(np.linalg.det(np.eye(4)[list(p)]))
up=lambda R:np.einsum('aebf,ex,fy->axby',R,eta,eta)
def dual(R): return .5*np.einsum('abmn,mx,ny,xycd->abcd',eps,eta,eta,R)
def Q(R,S):   # symmetrized bilinear Bel-Robinson
    f=lambda A,B:np.einsum('aecf,bxdy,ex,fy->abcd',A,B,eta,eta)
    q=f(R,S)+f(dual(R),dual(S)); return .5*(q+q.transpose(1,0,2,3))
def wave_curv(w,E):  # covector w with w_T=1
    o=np.einsum; return o('a,c,bd->abcd',w,w,E)-o('b,c,ad->abcd',w,w,E)-o('a,d,bc->abcd',w,w,E)+o('b,d,ac->abcd',w,w,E)
def frame(n):
    a=np.cross(n,[.3,.5,.81]); a/=np.linalg.norm(a); return a,np.cross(n,a)
def tt(n):
    a,b=frame(n); c=rng.normal(size=2); M=np.zeros((4,4)); M[1:,1:]=c[0]*(np.outer(a,a)-np.outer(b,b))+c[1]*(np.outer(a,b)+np.outer(b,a)); return M/np.linalg.norm(M)
def cov(n): return np.concatenate([[1.],-n])   # w = p/p_T for p = (-|k|... ) up to sign
def V(p,h):  # D_a T_b linearized: T_b=-n d_b t; i factored out; p covector
    tau=np.zeros(4); tau[0]=.5*h[0,0]*1.0         # T_0=-n, n=1-h_00/2 -> dT_0=+h_00/2
    Tl=eta@T; G=.5*(np.einsum('a,bc->abc',p,h)+np.einsum('b,ac->abc',p,h)-np.einsum('c,ab->abc',p,h))
    return np.outer(p,tau)-np.einsum('abc,c->ab',G,T)
# (1)
e=0
for _ in range(200):
    n=rng.normal(size=3); n/=np.linalg.norm(n); w=cov(n); E,F=tt(n),tt(n)
    q=Q(wave_curv(w,E),wave_curv(w,F)); e=max(e,abs(q-2*np.einsum('a,b,c,d->abcd',w,w,w,w)*np.sum(E*F)).max())
print('(1) max deviation of Q from 2 w^4 <E,E\'>:',f'{e:.1e}')
def gauge_h(p):  # general h with p^a h_ab = p_b tr h /2 (wave gauge): TT part + L_Y eta, for null p
    n=-p[1:]/p[0]; Y=rng.normal(size=4); return tt(n)+(np.outer(p,Y)+np.outer(Y,p))/np.linalg.norm(p)
def rot(ax,a,v): return v*np.cos(a)+np.cross(ax,v)*np.sin(a)+ax*(ax@v)*(1-np.cos(a))
print('(2) sup |V:Q(W2,W3)|/|p1|, W3 with the same covector as W2 (N>>nu), h in wave gauge; and the same without the gauge condition')
for th in (1,.3,.1,.03,.01):
    m=mm=r=0
    for _ in range(3000):
        n=rng.normal(size=3); n/=np.linalg.norm(n); ax=frame(n)[0]; n1=rot(ax,th,n); w=cov(n); p1=cov(n1)
        q=Q(wave_curv(w,tt(n)),wave_curv(w,tt(n))); up1=np.einsum('abcd,c,d,ax,by->xy',q,T,T,eta,eta)
        h=gauge_h(p1); num=abs(np.sum(V(p1,h)*up1)); m=max(m,num); r=max(r,num/abs(p1@eta@w))
        g=rng.normal(size=(4,4)); g=g+g.T; g/=np.linalg.norm(g); mm=max(mm,abs(np.sum(V(p1,g)*up1)))
    print(f'  angle {th:5}: numerator {m:.2e} (over angle^2: {m/th**2:.2f}); numerator/(p1.w2): {r:.2f}; no gauge: {mm:.2f}')
print('(3) near-null triples: min |w1.w2|/|q|^2 with |w_i^2|<=lam, |q|^2>=8 lam')
for lam in (1e-2,1e-4):
    m=9
    for _ in range(100000):
        a,b=[(lambda v:v/np.linalg.norm(v)*np.sqrt(1+lam*rng.uniform(-1,1)))(rng.normal(size=3)) for _ in range(2)]
        if rng.random()<.7: b=a+rng.normal(size=3)*np.sqrt(lam)*4; b*=np.sqrt(1+lam*rng.uniform(-1,1))/np.linalg.norm(b)
        q=a-b; 
        if q@q<8*lam: continue
        m=min(m,abs(a@b-1)/(q@q))
    print(f'  lam={lam:g}: {m:.3f}  (claim >= 3/8)')
