"""Identify solutions: pole rates kappa, psi against (1-kappa)(2-kappa)/2 (metrics with a Killing field d_z, [K,d_z]=-c d_z, c=2-kappa),
and the Killing defect min |L_V g|/|V| over V=e^{-cs}v(y), v polynomial, with c=2-kappa_N."""
from kap import *
def defect(S,c,cw,m=10):
    U=S.J@c; P=len(U); g=np.zeros((P,4,4)); d=np.zeros((P,4,4,4)); h=np.zeros((4,4,4,4))
    for p in range(P): unpack(U[p],g[p],d[p],h)
    x,z,w=S.x,S.z,S.w; W=2*x*x-1; I=np.eye(m+1); T=lambda v,k:np.array([C.chebval(v,C.chebder(I[i],k) if k else I[i]) for i in range(m+1)]); Tz,Tz1,Tw,Tw1=T(z,0),T(z,1),T(W,0),2*T(W,1); L_=[];V_=[]
    fr=np.linalg.eigh(g); G=np.einsum('pia,pa,pja->pij',fr[1],np.abs(fr[0]),fr[1])     # positive metric for norms
    ch=np.linalg.cholesky(G); ci=np.linalg.inv(ch)
    for comp in ((0,1,3,2) if S.B.twist else (0,1,3)):
        dg=1 if comp in (1,2) else 0
        for b in range((m-dg)//2+1):
            for a in range(m-dg-2*b+1):
                f=Tz[a]*Tw[b]; fz=Tz1[a]*Tw[b]; fx=2*x*Tz[a]*Tw1[b]; V=np.zeros((P,4)); dV=np.zeros((P,4,4))
                if comp in (0,3): V[:,comp]=f; dV[:,1,comp]=fx; dV[:,3,comp]=fz
                elif comp==1: V[:,1]=x*f; dV[:,1,1]=f+x*fx; dV[:,3,1]=x*fz; dV[:,2,2]=f
                else: V[:,2]=x*f; dV[:,1,2]=f+x*fx; dV[:,3,2]=x*fz; dV[:,2,1]=-f
                dV[:,0,:]=-cw*V
                L=np.einsum('pc,pcab->pab',V,d); q=np.einsum('pbc,pca->pab',dV,g); L+=q+np.swapaxes(q,1,2); L=np.einsum('pia,pab,pjb->pij',ci,L,ci)
                L_.append((L.reshape(P,16)*w[:,None]).ravel()); V_.append((np.einsum('pai,pa->pi',ch,V)*w[:,None]).ravel())
    A=np.array(L_).T; B=np.array(V_).T; u,s,vt=np.linalg.svd(B,full_matrices=False); k=s>1e-9*s[0]; return np.linalg.svd(A@(vt[k].T/s[k]),compute_uv=False)[-3:]
def identify(S,c):
    KPin(S,(0,0)); q=axis_kappa(S,c); s=summary(S,c); k=[float(q[0][0]),float(q[1][0])]; df=defect(S,c,2-k[0])
    return dict(kappa=k,psi=s['psi'],phase=s['phase'],psi_formula=.5*(1-k[0])*(2-k[0]),killing_defect=[float('%.3g'%v) for v in df],m=float('%.3g'%S.merit(c)),amp=s['amp'],D=s['D'])
if __name__=='__main__':
    import glob; C_={}
    for f in sys.argv[1:]:
        c=np.load(f); 
        for n in (6,8,10,12,14):
            for tw in (False,True):
                if Basis(n,tw).N==len(c): 
                    if (n,tw) not in C_: C_[n,tw]=Solver(n,tw)
                    try: r=identify(C_[n,tw],c); print(os.path.basename(f),'n',n,json.dumps({k:(np.round(v,5).tolist() if k!='m' else v) for k,v in r.items()}),flush=True)
                    except Exception as e: print(f,repr(e)[:80])
