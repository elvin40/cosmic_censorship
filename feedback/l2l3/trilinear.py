"""(1) The cubic term k:(F Fbar) does not vanish on complex resonant triples: no local cubic correction of the energy.
(2) Real triples: multiplier M = numerator/D is bounded, and angle*|dM/d(angle)| is bounded (used in the outline of Theorem 4.2)."""
import numpy as np
rng = np.random.default_rng(0)
# ---------- (1) complex momenta p_j = lam_j x mu (all mu parallel): sum p = 0, p_j null; no sum over conj.
s = [np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
vec = lambda P: np.array([np.trace(P@m)/2 for m in s])         # P = p0 + p.sigma
def field(p, sign):   # null complex 3-vector m with sign*i p x m = p0 m, m.p = 0 ; F = m m
    om, xi = p[0], p[1:]
    C = sign*1j*np.array([[0,-xi[2],xi[1]],[xi[2],0,-xi[0]],[-xi[1],xi[0],0]])
    w,U = np.linalg.eig(C); i = np.argmin(abs(w-om)); m = U[:,i]; m = m/np.linalg.norm(m)
    assert abs(w[i]-om)<1e-7*(1+abs(om)) and abs(m@m)<1e-6, (w,om,m@m)
    return np.outer(m,m)
def total(br):
    l = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); mu = rng.normal(size=2)+1j*rng.normal(size=2)
    l = [l[0],l[1],-l[0]-l[1]]
    P = [np.outer(a,mu) if br==0 else np.outer(mu,a) for a in l]; p = [vec(a) for a in P]
    assert np.allclose(sum(p),0) and all(abs(a[0]**2-a[1:]@a[1:])<1e-9 for a in p)
    F = [field(p[0],1),field(p[1],1),field(p[2],-1)]; w = [a[0] for a in p]
    c = np.einsum('ab,ac,bc',F[0],F[1],F[2])
    return c, w[0]*(w[1]*w[2])**2*c+w[1]*(w[0]*w[2])**2*c, abs(sum(w))
for br in (0,1):
    v=[total(br) for _ in range(5)]
    print('branch',br,'|contraction|:',[f'{abs(a[0]):.3g}' for a in v],' |symmetrized cubic term|:',[f'{abs(a[1]):.3g}' for a in v],' sum of frequencies:',f'{max(a[2] for a in v):.1e}')
# ---------- (2)
def proj(n,h):   # projector on helicity h symmetric tensors m m
    a = np.cross(n,[0.3,0.5,0.81]); a/=np.linalg.norm(a); b=np.cross(n,a); m=(a+1j*h*b)/np.sqrt(2)
    return np.outer(m,m)
def M(x1,x2,sg,h,T):
    x3=x1+x2; w1=np.linalg.norm(x1)*sg[0]; w2=np.linalg.norm(x2)*sg[1]; w3=np.linalg.norm(x3)*sg[2]
    P=[]
    for x,w,hh,t in ((x1,w1,h,T[0]),(x2,w2,1,T[1]),(x3,w3,1,T[2])):
        m=proj(x/w,hh); P.append(m*np.vdot(m,t))
    return abs(w1)*np.einsum('ab,ac,bc',P[0],P[1],P[2].conj())/(w1+w2-w3)
def rot(ax,a,v): return v*np.cos(a)+np.cross(ax,v)*np.sin(a)+ax*(ax@v)*(1-np.cos(a))
for ratio in (1.,1e-1,1e-2,1e-3):
    mx=0; dm=0; 
    for _ in range(40000):
        n=rng.normal(size=3); n/=np.linalg.norm(n); ax=np.cross(n,rng.normal(size=3)); ax/=np.linalg.norm(ax)
        th=10**rng.uniform(-3,0)*np.pi; x2=n; x1=ratio*rng.uniform(.5,1.5)*rot(ax,th,n)
        x3=x1+x2
        ang=lambda a,b: np.arctan2(np.linalg.norm(np.cross(a,b)),abs(a@b))   # distance to parallel or antiparallel
        tmin=min(ang(x1,x2),ang(x1,x3)) if ratio<.5 else min(ang(x1,x2),ang(x1,x3),ang(x2,x3))
        if tmin<1e-4: continue
        T=[]
        for _ in range(3):
            q=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); T.append(q/np.linalg.norm(q))
        sg=rng.choice([-1,1],3); h=rng.choice([-1,1])
        d=1e-4*tmin; b=rng.normal(size=3); b/=np.linalg.norm(b)
        m0=M(x1,x2,sg,h,T); m1=M(x1,rot(b,d,x2),sg,h,T); m2=M(rot(b,d,x1),x2,sg,h,T)
        mx=max(mx,abs(m0)); dm=max(dm,tmin*abs(m1-m0)/d,tmin*abs(m2-m0)/d)
    print(f'|xi1|/|xi2| ~ {ratio:g}: sup|M| = {mx:.3f}, sup angle*|dM/dangle| = {dm:.3f}')
