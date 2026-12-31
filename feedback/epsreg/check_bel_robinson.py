# Checks the two pointwise Bel-Robinson bounds used in EPS_REGULARITY.md, section 3.1:
#   |Q_ab00 k^ab| <= sqrt(2/3)|k| Q_0000  (k trace-free),  |Q_a000| <= Q_0000,
# with Q built from a Weyl tensor assembled from (E,H), and the trace/identity formulas.
import numpy as np, itertools
rng=np.random.default_rng(0)
def perm(p):
    s=1;p=list(p)
    for i in range(len(p)):
        for j in range(i): s*=np.sign(p[i]-p[j])
    return s
e3=np.zeros((3,)*3); e4=np.zeros((4,)*4)
for p in itertools.permutations(range(3)): e3[p]=perm(p)
for p in itertools.permutations(range(4)): e4[p]=perm(p)
m=np.diag([-1.,1,1,1])
def stf():
    a=rng.normal(size=(3,3)); a=a+a.T; return a-np.eye(3)*np.trace(a)/3
def weyl(E,H):
    W=np.zeros((4,)*4)
    for a,b in itertools.product(range(3),repeat=2):
        W[a+1,0,b+1,0]=W[0,a+1,0,b+1]=E[a,b]; W[a+1,0,0,b+1]=W[0,a+1,b+1,0]=-E[a,b]
    X=-np.einsum('abp,cdq,pq->abcd',e3,e3,E)          # purely spatial part
    Y=np.einsum('abp,pc->abc',e3,H)                   # W_{abc0}
    W[1:,1:,1:,1:]=X; W[1:,1:,1:,0]=Y; W[1:,1:,0,1:]=-Y
    W[1:,0,1:,1:]=np.einsum('abc->cab',Y); W[0,1:,1:,1:]=-np.einsum('abc->cab',Y)
    return W
best=[0,0]
def Qof(W):
    up=lambda T:np.einsum('ambn,mp,nq->apbq',T,m,m)
    D=.5*np.einsum('abmn,mp,nq,pqcd->abcd',e4,m,m,W)
    f=lambda A:np.einsum('ambn,cmdn->abcd',A,np.einsum('cpdq,pm,qn->cmdn',A,m,m))
    return f(W)+f(D)   # Q_{a c? }: Q_{abcd}=W_{a m c n}W_b^m_d^n+dual, index order handled below
for i in range(4000):
    E,H=stf(),stf(); W=weyl(E,H)
    if i==0:
        assert np.allclose(np.einsum('abcd,ac->bd',W,m),0) and np.allclose(W+np.transpose(W,(0,2,3,1))+np.transpose(W,(0,3,1,2)),0)
    F=Qof(W)                      # F[a,b,c,d]=W_{a m b n}W_{c}^m_d^n+dual
    Q=np.transpose(F,(0,2,1,3))   # Q[a,c,b,d]
    if i==0: assert np.allclose(Q,np.transpose(Q,(2,1,0,3))) and np.allclose(np.einsum('abcd,ab->cd',Q,m),0)
    q=Q[0,0,0,0]; assert np.isclose(q,(E**2).sum()+(H**2).sum())
    S=Q[1:,1:,0,0]; tf=S-np.eye(3)*np.trace(S)/3
    assert np.allclose(tf,-2*(E@E+H@H)+2/3*np.eye(3)*q)
    best[0]=max(best[0],np.linalg.norm(tf)/q); best[1]=max(best[1],np.linalg.norm(Q[1:,0,0,0])/q)
E=np.diag([2.,-1,-1]);S=Qof(weyl(E,0*E)).transpose(0,2,1,3); t=S[1:,1:,0,0]; t=t-np.eye(3)*np.trace(t)/3
print('max ratios',best,'bounds',np.sqrt(2/3),1,'; attained at diag(2,-1,-1):',np.linalg.norm(t)/S[0,0,0,0])
assert best[0]<=np.sqrt(2/3)+1e-9 and best[1]<=1+1e-9
