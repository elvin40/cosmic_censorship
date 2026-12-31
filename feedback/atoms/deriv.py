"""As scan.py, for the derivatives of every library quantity along rays (d/dy) and along cones (d/dv): centered differences over one cell. deriv.py N npairs nproc -> resd/N_seed.npz, O[quantity, dir(0=y,1=v), 4]"""
from scan import *;import scan
def job(a):
    N,sd=a;F='resd/%d_%d.npz'%a
    if os.path.exists(F): return sd,'done'
    kind,x,f1,f2=pair(sd);v=np.linspace(0,1,N);I,J=labels(N);o=(I>0)&(J<N-1)&(J-I>(N-1)//40+2);I,J=I[o],J[o];h1,h2=f1(v),f2(v);d=v[1];O=None
    P=[]
    for h in (h1,h2,(h1+h2)/2):
        B=base(v,h);P.append([lib(B,s,v) for s in ((I-1,J),(I+1,J),(I,J-1),(I,J+1))])
    n=list(P[0][0]);O=np.full((len(n),2,4),np.nan,np.float32)
    for i,k in enumerate(n):
        for z in (0,1):
            q1,q2,qm=[(p[2*z+1][k]-p[2*z][k])/2/d for p in P];S=[max(abs(p[2*z][k]),key=lambda t:-1 if t!=t else t) if 0 else np.nanmax(abs(p[2*z][k])) if np.isfinite(p[2*z][k]).any() else 0 for p in P]
            ok=np.isfinite(q1+q2+qm)
            if ok.sum()<5: continue
            q1,q2,qm=q1[ok],q2[ok],qm[ok];D=q1+q2-2*qm;D=np.where(abs(D)<1e-14/d*max(S),0,D);s=abs(D).max()+1e-300;w=abs(q1-qm)+abs(q2-qm)+1e-6*abs(qm).max()+1e-300
            O[i,z]=(-D.min()/s,D.max()/s,(-D/w).max(),(D/w).max())
    np.savez_compressed(F,O=O);return sd,kind
if __name__=='__main__':
    N,n,m=map(int,sys.argv[1:4]);os.makedirs('resd',exist_ok=True)
    with get_context('fork').Pool(m) as p:
        for q in p.imap_unordered(job,[(N,s) for s in range(n)]): print(*q,flush=True)
