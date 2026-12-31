"""Moving cone over K equal time steps per half period, axis h_x: Q_{k+1}(S_k p) >= mu_k Q_k(p), Q_k=(u_k,p)^2-gamma_k N_k. Largest gamma_{k+1} for given gamma_k; iterated over half periods.
Prints the largest delta for which gamma_{k+1}=e^{-delta H/K}*(largest value) has a periodic positive solution (negative: no invariant family), for each K.
usage: chain.py name m a0 a1 g be K1 K2 ..."""
from hmap import *
def nxt(s2,a,c,gam,W=26.):
    """max log gamma' over mu; a=U^T S^T u', c=U^T u"""
    def top(L):
        out=[]
        for l in L:
            mu=np.exp(l); a1=a/np.exp(l/2); s1=s2/mu; lo,hi=-40.,8.
            def ok(y):
                d=gam-np.exp(y)*s1; n=(d<0).sum()
                if n>1: return False
                G=np.array([[1+(a1*a1/d).sum(),(a1*c/d).sum()],[(a1*c/d).sum(),-1+(c*c/d).sum()]]); e=np.linalg.eigvalsh(G); return (n==0 and e[0]<0<e[1]) or (n==1 and e[1]<0)
            if not ok(lo): out.append(-1e9); continue
            for _ in range(30):
                m=(lo+hi)/2
                if ok(m): lo=m
                else: hi=m
            out.append(lo)
        return np.array(out)
    c0=np.log((a@a)+1e-300); w=W
    L=np.linspace(np.log(s2[-1])-W,np.log(s2[-1])+4,31)
    for _ in range(3): v=top(L); k=int(v.argmax()); L=np.linspace(L[max(k-1,0)],L[min(k+1,len(L)-1)],9)
    v=top(L); k=int(v.argmax()); return v[k],L[k]
def pre(b,m,q,K,SG,quot=True,kind='amp'):
    Bs=splines(b,m); g=b.Q; D=[]
    for k in range(K+1):
        f=b.f((k/K)%1); w=np.r_[0,weight(b,f,q)[0]]; r=np.sqrt(g*w); pr=lambda Y:Y
        if quot: ez=r*f['Vx']; ez/=np.linalg.norm(ez); pr=lambda Y,ez=ez:Y-np.outer(ez,ez@Y) if Y.ndim>1 else Y-ez*(ez@Y)
        u=pr(r*f['hx']); u/=np.linalg.norm(u); D.append((r,pr,u))
    P=[]
    for k in range(K):
        r,pr,u=D[k]; r1,pr1,u1=D[k+1]; Z=pr(r[:,None]*Bs); Uq,sv,Vt=np.linalg.svd(Z,full_matrices=False); kp=sv>1e-6*sv[0]; T=Vt[kp].T/sv[kp]; S1=pr1(r1[:,None]*(SG[k]@(Bs@T))); s2,U=np.linalg.eigh(S1.T@S1); s2=np.maximum(s2,1e-300); P.append((s2,U.T@(S1.T@u1),U.T@(Uq[:,kp].T@u)))
    return P
def run(P,dl,per=5):
    y=-.02; prev=None; K=len(P); L=0
    for p in range(per):
        L=0
        for s2,a,c in P:
            v,l=nxt(s2,a,c,np.exp(y)); y=min(v,-1e-3)-dl/K; L+=l/2
            if y<-16: return False,y,L
        if prev is not None and abs(y-prev)<.02: return True,y,L
        prev=y
    return y>-12 and abs(y-prev)<.3,y,L
if __name__=='__main__':
    nm,m=sys.argv[1],int(sys.argv[2]); q=tuple(float(v) for v in sys.argv[3:7])+(0.,); Ks=[int(v) for v in sys.argv[7:]]; b=Bg(nm); KM=max(Ks); assert b.n%KM==0; S=segs(b,KM); quot=not os.environ.get('NOQ')
    for K in Ks:
        SG=[]
        for k in range(K):
            M1=np.eye(b.N)
            for r in range(KM//K): M1=S[k*(KM//K)+r]@M1
            SG.append(M1)
        P=pre(b,m,q,K,SG,quot); lo,hi=-16.,14.; ok,y,L=run(P,lo)
        if not ok: print(nm,q,'K',K,'no family even with delta H = %.0f'%lo,flush=True); continue
        for _ in range(7):
            md=(lo+hi)/2; o,y1,L1=run(P,md)
            if o: lo,y,L=md,y1,L1
            else: hi=md
        print(nm,q,'K %d step %.2f: largest delta*H = %.2f (per unit time %.2f), log gamma at phase 0 %.2f, mean s %.3f'%(K,b.H/K,lo,lo/b.H,y,L/b.H),flush=True)
