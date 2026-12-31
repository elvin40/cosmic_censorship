"""Leading symbol of the canonical energy of K on perturbations with null covector k: Q_k(h)=-(k.K)(-k.n)... times (h.h-tr^2/2); constraint A h = k^a(h_ab-eta_ab tr/2)=0.
Finsler: Q+mu A^T A >= 0 on the quotient by gauge. Point: Kasner(-1,2,2)/3, t=1, collapse t->0, just inside and outside N at a point with drift."""
import numpy as np
eta=np.diag([-1.,1,1,1]); idx=[(a,b) for a in range(4) for b in range(a,4)]
def H(v): h=np.zeros((4,4)); 
def mats(k):                      # k upper index, orthonormal frame
    E=[]; 
    for a,b in idx: m=np.zeros((4,4)); m[a,b]=m[b,a]=1; E.append(m)
    up=lambda m: eta@m@eta; tr=lambda m: np.trace(eta@m)
    M=np.array([[np.sum(up(p)*q)-.5*tr(p)*tr(q) for q in E] for p in E])
    A=np.array([k@(m-.5*eta*tr(m)) for m in E]).T
    return M,A,E
rng=np.random.default_rng(0); from collections import Counter; C=Counter()
p=np.array([-1,2,2])/3; X=np.array([.35,2.7,0.])          # point at t=1
beta=(1-p)*X; K=np.r_[-1.,beta]                            # frame: e0 = future (t decreasing); K = -e0+beta
print('g(K,K) =',K@eta@K,' (K spacelike if >0)')
for _ in range(400):
    v=rng.normal(size=3); v/=np.linalg.norm(v); k=np.r_[1.,v]
    M,A,E=mats(k); u,s,vt=np.linalg.svd(A); N=vt[(s>1e-10).sum():].T
    ev=np.linalg.eigvalsh(N.T@M@N); sg=np.sign(-(k@eta@(-K)))   # energy sign for -K (future directed inside)
    C[(int((ev>1e-9).sum()),int((ev<-1e-9).sum()),int((abs(ev)<1e-9).sum()),int(sg))]+=1
    full=np.linalg.eigvalsh(M)
print('signature of the algebraic form on all h: +%d -%d'%((full>1e-9).sum(),(full<-1e-9).sum()))
print('(plus,minus,null) on constraint space, sign of energy density -> count:',dict(C))
