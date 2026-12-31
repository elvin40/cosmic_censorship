"""One formula, fixed constants. Q(p)=<h_x,p>^2-c2*N(h_x)*N(p) modulo V_x, N(p)=int w p^2. For each phase and each c2 on a grid: W. Also random and simple axes chi in place of h_x (same weight, best c2).
usage: fixed.py name m K"""
from hmap import *
GS=(.05,.1,.15,.2,.25,.3,.35,.4,.5); QS=[(1,-2,1,0,0),(1,-2,1,1,0),(2,-2,1,0,0),(2,-2,1,1,0)]
def setup(b,S,Bs,f,q):
    w=np.r_[0,weight(b,f,q)[0]]; r=np.sqrt(b.Q*w); ez=r*f['Vx']; ez/=np.linalg.norm(ez); pr=lambda Y:Y-np.outer(ez,ez@Y); Z=pr(r[:,None]*Bs); Uq,sv,Vt=np.linalg.svd(Z,full_matrices=False); k=sv>1e-6*sv[0]; T=Vt[k].T/sv[k]; Q0=Uq[:,k]; S1=pr(r[:,None]*(S@(Bs@T))); return r,Q0,S1,S1.T@S1,(lambda c:(lambda v:v/np.linalg.norm(v))((lambda v:v-(v@ez)*ez)(r*c)))
if __name__=='__main__':
    nm,m,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); b=Bg(nm); assert b.n%K==0; SG=segs(b,K); Bs=splines(b,m); x=b.x; rg=np.random.default_rng(0); T={}; A={}
    for k in range(K):
        S=np.eye(b.N)
        for r in range(K): S=SG[(k+r)%K]@S
        f=b.f(k/K); X=x/f['rc']; ax={'theta_x':b.o.D@f['th'],'1':np.ones(b.N),'1/(1+X)':1/(1+X),'1/(1+X)^2':1/(1+X)**2,'h_x other phase':b.f((k/K+.5)%1)['hx']}
        for i in range(12): c=rg.normal(size=8); s=np.arcsinh(X); ax['rand%d'%i]=np.cos(np.outer(s/s[-1],np.arange(8))*np.pi)@c/(1+X)
        for q in QS:
            r,Q0,S1,Sg,ax1=setup(b,S,Bs,f,q); lm=np.linspace(0,2*3.4*b.H,120); u=ax1(f['hx'])
            for g in GS: T.setdefault((q,g),[]).append(width(None,Sg,S1.T@u,Q0.T@u,[g],lm)[0])
            if q==QS[2]:
                for n,c in ax.items(): v=ax1(c); A.setdefault(n,[]).append(width(None,Sg,S1.T@v,Q0.T@v,np.exp(np.linspace(-5,-.2,12)),lm)[0])
    for q in QS: print(nm,'H %.2f'%b.H,q,'min over phases of W for c2 in',GS,':',' '.join('%.2f'%min(T[q,g]) for g in GS),flush=True)
    for n in ('theta_x','1','1/(1+X)','1/(1+X)^2','h_x other phase'): print('   axis %-16s'%n,' '.join('%5.1f'%v for v in A[n]))
    R=np.array([A['rand%d'%i] for i in range(12)]); print('   random axes: share of (axis, phase) with W>0: %.2f; axes that pass at all phases: %d of 12'%((R>0).mean(),(R>0).all(1).sum()),flush=True)
