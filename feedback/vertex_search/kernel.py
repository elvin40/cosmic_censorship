"""Smooth zero modes modulo gauge: small values of q=|dRic h|/|h mod Lie derivatives| over polynomial h (degree n)."""
from inv import *
def zero_modes(S,c,extra=4,outer=.0):
    U=S.J@c; R,D,_=linearize(U); w=S.w; A=(np.einsum('pak,pkj->paj',D[:,S.rows],S.J)*w[:,None,None]).reshape(-1,S.B.N)
    g=np.zeros((len(U),4,4)); d=np.zeros((len(U),4,4,4)); 
    h=np.zeros((4,4,4,4))
    for p in range(len(U)): unpack(U[p],g[p],d[p],h)
    m=S.n+extra; x,z=S.x,S.z; P=len(x); W=2*x*x-1; I=np.eye(m+1); T=lambda v,k:np.array([C.chebval(v,C.chebder(I[i],k) if k else I[i]) for i in range(m+1)])
    Tz,Tz1,Tw,Tw1=T(z,0),T(z,1),T(W,0),2*T(W,1); cols=[]
    for comp in ((0,1,3,2) if S.B.twist else (0,1,3)):
        dg=1 if comp in (1,2) else 0
        for b in range((m-dg)//2+1):
            for a in range(m-dg-2*b+1):
                f=Tz[a]*Tw[b]; fz=Tz1[a]*Tw[b]; fx=2*x*Tz[a]*Tw1[b]; V=np.zeros((P,4)); dV=np.zeros((P,4,4))   # dV[p,b,a]=d_b V^a
                if comp in (0,3): V[:,comp]=f; dV[:,1,comp]=fx; dV[:,3,comp]=fz
                elif comp==1: V[:,1]=x*f; dV[:,1,1]=f+x*fx; dV[:,3,1]=x*fz; dV[:,2,2]=f       # (x f, y f)
                else: V[:,2]=x*f; dV[:,1,2]=f+x*fx; dV[:,3,2]=x*fz; dV[:,2,1]=-f              # (-y f, x f)
                L=np.einsum('pc,pcab->pab',V,d); q=np.einsum('pbc,pca->pab',dV,g); L+=q+np.swapaxes(q,1,2)
                cols.append(np.stack([L[:,i,j]*(1 if i==j else 2**.5) for i,j in PAIR],1).ravel()*np.repeat(w,10))
    G=np.array(cols).T; G/=np.linalg.norm(G,axis=0)
    Hm=(S.J.reshape(P,10,10,-1)[:,:,0]*np.array([1 if a==b else 2**.5 for a,b in PAIR])[None,:,None]*w[:,None,None]).reshape(-1,S.B.N)
    Q,s,_=np.linalg.svd(G,full_matrices=False); Q=Q[:,s>1e-10*s[0]]; H2=Hm-Q@(Q.T@Hm)
    M=np.vstack([A,H2]); u,s,vt=np.linalg.svd(M,full_matrices=False); k=s>1e-7*s[0]; Bk=(vt[k].T/s[k])
    ss=np.linalg.svd(A@Bk)[1]; ss=np.sort(ss); return ss/np.sqrt(np.maximum(1-ss**2,1e-300)),(~k).sum()
if __name__=='__main__':
    import sys
    for tw in (False,True):
        for n in (4,6,8,10,12):
            S=Solver(n,tw,over=5); q,k=zero_modes(S,S.fit(cone(4/3,1/3,.75*1.6,3*1.6))); print('Kasner twist' if tw else 'Kasner',n,'gauge dim',k,'smallest q',np.array2string(q[:6],precision=2),flush=True)
        for n in (4,6,8,10,12):
            S=Solver(n,tw,over=5); q,k=zero_modes(S,S.fit(FLAT)); print('flat twist' if tw else 'flat',n,'gauge dim',k,'smallest q',np.array2string(q[:6],precision=2),flush=True)
