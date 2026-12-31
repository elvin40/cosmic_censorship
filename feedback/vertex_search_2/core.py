"""Self-similar vacuum metrics g=e^{2s}G(s,y), G periodic in s (frequency om) or independent of s; y in the unit ball of R^3.
Unknowns: coefficients c[Fourier mode, spatial dof] (+ om). Optional massless scalar as 11th field (Ric=2 dphi dphi), used only as a control.
Center regular by polynomial basis; smooth past cone built in (N lies inside the ball because |y|=1 is spacelike). LM on Ric=0."""
import sys,os; os.environ.setdefault('NUMBA_NUM_THREADS','5'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4'); os.environ.setdefault('OPENBLAS_NUM_THREADS','4')
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vertex_search'))
import numpy as np, numba as nb, itertools
from vs import inv4,chris,PAIR,PI,Basis,nodes
from numpy.polynomial import chebyshev as C
nb.set_num_threads(int(os.environ['NUMBA_NUM_THREADS']))
SPJ=[(a,b) for a in range(3) for b in range(a,3)]
# jets per field: 0 v, 1-3 d_i, 4-9 d_ij, 10 s, 11-13 s i, 14 ss
@nb.njit(cache=True,error_model='numpy')
def unp(j,g,d,h):
    p=0
    for a in range(4):
        for b in range(a,4):
            q=15*p; p+=1; v=j[q]; vs=j[q+10]
            g[a,b]=g[b,a]=v; t=2*v+vs; d[0,a,b]=d[0,b,a]=t; t=4*v+4*vs+j[q+14]; h[0,0,a,b]=h[0,0,b,a]=t
            for c in range(3):
                e=j[q+1+c]; d[c+1,a,b]=d[c+1,b,a]=e; t=2*e+j[q+11+c]
                h[0,c+1,a,b]=h[0,c+1,b,a]=h[c+1,0,a,b]=h[c+1,0,b,a]=t
            r=4
            for c in range(3):
                for f in range(c,3):
                    e=j[q+r]; r+=1; h[c+1,f+1,a,b]=h[c+1,f+1,b,a]=h[f+1,c+1,a,b]=h[f+1,c+1,b,a]=e
@nb.njit(cache=True,error_model='numpy')
def ric(j,out):
    g=np.zeros((4,4),j.dtype); d=np.zeros((4,4,4),j.dtype); h=np.zeros((4,4,4,4),j.dtype)
    unp(j,g,d,h); G=inv4(g); lo,up=chris(G,d); k=0; sc=len(j)>150
    for a in range(4):
        for b in range(a,4):
            s=j[0]*0
            for c in range(4):
                for e in range(4):
                    t=(h[a,e,c,b]+h[c,b,a,e]-h[c,e,a,b]-h[a,b,c,e])/2
                    for f in range(4): t+=lo[f,a,e]*up[f,c,b]-lo[f,c,e]*up[f,a,b]
                    s+=G[c,e]*t
            if sc: s-=2*j[160 if a==0 else 150+a]*j[160 if b==0 else 150+b]
            out[k]=s; k+=1
    out[10]=j[0]*0
    if sc:                                             # box phi
        f1=np.zeros(4,j.dtype); f2=np.zeros((4,4),j.dtype); f1[0]=j[160]; f2[0,0]=j[164]; r=154
        for a in range(3):
            f1[a+1]=j[151+a]; f2[0,a+1]=f2[a+1,0]=j[161+a]
            for b in range(a,3): f2[a+1,b+1]=f2[b+1,a+1]=j[r]; r+=1
        s=j[0]*0
        for a in range(4):
            for b in range(4):
                t=f2[a,b]
                for c in range(4): t-=up[c,a,b]*f1[c]
                s+=G[a,b]*t
        out[10]=s
@nb.njit(cache=True,error_model='numpy')
def krs(j,out):
    """Riem.Riem and Riem.*Riem"""
    g=np.zeros((4,4),j.dtype); d=np.zeros((4,4,4),j.dtype); h=np.zeros((4,4,4,4),j.dtype)
    unp(j,g,d,h); G=inv4(g); lo,up=chris(G,d); R=np.zeros((4,4,4,4),j.dtype)
    for c in range(4):
        for a in range(4):
            for e in range(4):
                for b in range(4):
                    t=(h[a,e,c,b]+h[c,b,a,e]-h[c,e,a,b]-h[a,b,c,e])/2
                    for f in range(4): t+=lo[f,a,e]*up[f,c,b]-lo[f,c,e]*up[f,a,b]
                    R[c,a,e,b]=t
    A=np.zeros((4,4,4,4),j.dtype); B=np.zeros((4,4,4,4),j.dtype)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for f in range(4):
                    s=j[0]*0
                    for e in range(4): s+=G[a,e]*R[e,b,c,f]
                    A[a,b,c,f]=s
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for f in range(4):
                    s=j[0]*0
                    for e in range(4): s+=A[a,e,c,f]*G[e,b]
                    B[a,b,c,f]=s                       # R^{ab}_{cf}
    s=j[0]*0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for f in range(4): s+=B[a,b,c,f]*B[c,f,a,b]
    out[0]=s
@nb.njit(cache=True,parallel=True,error_model='numpy')
def lin(U,kind):
    P,m=U.shape; q=11 if kind==0 else 1; R=np.zeros((P,q)); D=np.zeros((P,q,m))
    for p in nb.prange(P):
        o=np.zeros(q,np.complex128); j=U[p].astype(np.complex128)
        if kind==0: ric(j,o)
        else: krs(j,o)
        R[p]=o.real
        for k in range(m):
            j[k]+=1e-30j
            if kind==0: ric(j,o)
            else: krs(j,o)
            D[p,:,k]=o.imag*1e30; j[k]=U[p,k]
    return R,D
@nb.njit(cache=True,parallel=True,error_model='numpy')
def val(U,kind):
    P=U.shape[0]; R=np.zeros((P,11 if kind==0 else 1))
    for p in nb.prange(P):
        if kind==0: ric(U[p],R[p])
        else: krs(U[p],R[p])
    return R
# ---------- finite groups of signed permutations
def gen(gs):
    G={tuple(np.eye(3,dtype=int).ravel())}; fr=list(G)
    while fr:
        n=[]
        for x in fr:
            for g in gs:
                y=tuple((np.array(x).reshape(3,3)@g).ravel())
                if y not in G: G.add(y); n.append(y)
        fr=n
    return [np.array(x).reshape(3,3) for x in sorted(G)]
_d=lambda *a:np.diag(a); c3=np.array([[0,0,1],[1,0,0],[0,1,0]]); c4=np.array([[0,-1,0],[1,0,0],[0,0,1]]); s4=np.array([[0,-1,0],[1,0,0],[0,0,-1]]); c2=np.array([[0,1,0],[1,0,0],[0,0,-1]]); mm=np.array([[0,1,0],[1,0,0],[0,0,1]])
D2=[_d(1,-1,-1),_d(-1,-1,1)]; inv=_d(-1,-1,-1)
GR={'D2h':gen(D2+[inv]),'D2':gen(D2),'Th':gen(D2+[inv,c3]),'T':gen(D2+[c3]),'Td':gen(D2+[c3,mm]),'O':gen(D2+[c3,c4]),'Oh':gen(D2+[c3,c4,inv]),
 'D4h':gen(D2+[c4,inv]),'D4':gen(D2+[c4]),'D2d':gen([s4]+D2),'D3d':gen([c3,-mm,inv]),'D3':gen([c3,-mm]),'C3v':gen([c3,mm]),'C2v':gen([_d(-1,1,1),_d(1,-1,1)]),'C4v':gen([c4,mm]),'C2':gen([_d(-1,-1,1)]),'Ci':gen([inv])}
class Cub:
    """polynomial tensors of total degree n invariant under a group of signed permutations (acting trivially on s)"""
    def __init__(b,n,group):
        b.n=n; b.G=GR[group]; b.group=group; seen=set(); b.fun=[]; pm=[]
        for g in b.G: pi=[int(np.argmax(np.abs(g[:,i]))) for i in range(3)]; pm.append((pi,[int(g[pi[i],i]) for i in range(3)]))
        for k,(a,c) in enumerate(PAIR):
            for e in itertools.product(range(n+1),repeat=3):
                if sum(e)>n or (k,e) in seen: continue
                acc={}
                for pi,sg in pm:
                    s=1; A=[]
                    for q in (a,c):
                        if q: s*=sg[q-1]; A.append(pi[q-1]+1)
                        else: A.append(0)
                    ne=[0]*3
                    for i in range(3): ne[pi[i]]=e[i]; s*=sg[i]**e[i]
                    kk=(PI[tuple(A)],tuple(ne)); acc[kk]=acc.get(kk,0)+s
                seen|=set(acc); acc={q:v/len(b.G)*1. for q,v in acc.items() if v}
                if acc: m=max(abs(v) for v in acc.values()); b.fun.append((sum(e),{q:v/m for q,v in acc.items()}))
        b.N=len(b.fun); b.deg=np.array([f[0] for f in b.fun])
    def key(b,j): return tuple(sorted(b.fun[j][1]))[0]
    def jets(b,Y):
        I=np.eye(b.n+1); T=[[np.array([C.chebval(Y[:,i],C.chebder(I[q],d) if d else I[q]) for q in range(b.n+1)]) for d in range(3)] for i in range(3)]
        J=np.zeros((len(Y),10,10,b.N)); D=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]+[tuple((i==a)+(i==c) for i in range(3)) for a,c in SPJ]
        for q,(_,f) in enumerate(b.fun):
            for (k,e),v in f.items():
                for m,o in enumerate(D): J[:,k,m,q]+=v*T[0][o[0]][e[0]]*T[1][o[1]][e[1]]*T[2][o[2]][e[2]]
        return J
    def pts(b,nr,nt):
        """Gauss points in ball reduced to one per orbit, plus shell r=1"""
        r,w=np.polynomial.legendre.leggauss(nr); r=np.append((r+1)/2,1.); w=np.append(w/2*r[:-1]**2,.3/nr**2); u,v=np.polynomial.legendre.leggauss(nt); ph=(np.arange(2*nt)+.29)*np.pi/nt
        S=np.array([[np.sqrt(1-a*a)*np.cos(p),np.sqrt(1-a*a)*np.sin(p),a] for a in u for p in ph]); vs=np.repeat(v,2*nt)/(4*nt); keep=b._fd(S); S=S[keep]; vs=vs[keep]*1.; vs/=vs.sum()
        return (r[:,None,None]*S[None]).reshape(-1,3),np.sqrt(3*np.outer(w,vs)).ravel()
    def _fd(b,S):
        # fundamental domain: points whose image under each g is not larger in a generic linear functional (Dirichlet cell of a generic direction)
        l=np.array([.31,.57,.761]); m=S@l; return np.all([S@(g.T@l)<=m+1e-12 for g in b.G],0)
    def bd(b,m):
        u=np.linspace(-1,1,2*m+1); ph=np.arange(4*m)*np.pi/(2*m); S=np.array([[np.sqrt(1-a*a)*np.cos(p),np.sqrt(1-a*a)*np.sin(p),a] for a in u for p in ph]); return S[b._fd(S)]
    rows=list(range(10))
class Axi:
    """axisymmetric about z; z reflection optional; scalar field optional; sph: spherical symmetry"""
    def __init__(b,n,twist=False,refl=True,scalar=False):
        b.n=n; b.B=Basis(n,twist); b.refl=refl; b.twist=twist; b.scalar=scalar; b.sel=np.array([q for q,(k,a,c) in enumerate(b.B.dof) if not refl or a%2==(k in (1,4))]); b.dof=[b.B.dof[q] for q in b.sel]
        from vs import DEG
        b.deg=np.array([a+2*c+DEG[k] for k,a,c in b.dof]); b.N=len(b.sel); b.rows=list(range(10)) if twist else [0,1,3,4,6,7,9]
    def key(b,j): return b.dof[j]
    def jets(b,Y): return b.B.jets(Y[:,0],Y[:,2]).reshape(len(Y),10,10,-1)[...,b.sel]
    def pts(b,nr,nt):
        x,z,w=nodes(nr,2*nt if b.refl else nt); k=z>0 if b.refl else z>-9; return np.stack([x[k],0*x[k],z[k]],1),w[k]*(np.sqrt(2) if b.refl else 1)
    def bd(b,m):
        t=np.linspace(0,np.pi/2 if b.refl else np.pi,m*(1 if b.refl else 2)+1); return np.stack([np.sin(t),0*t,np.cos(t)],1)
class Sph:
    """spherical: G_ss=a, G_si=b y_i, G_ij=c d_ij+e y_i y_j, phi; functions of r^2 of degree n. parity=True: phi odd harmonics, metric even"""
    def __init__(b,n): b.n=n; b.N=5*(n+1); b.deg=np.tile(np.arange(n+1),5); b.rows=[0,1,4,7,10]; b.scalar=True
    def key(b,j): return j//(b.n+1),j%(b.n+1)
    def jets(b,Y):
        x=Y[:,0]; o=0*x; I=np.eye(b.n+1); w=2*x*x-1; J=np.zeros((len(x),11,10,b.N))
        for q in range(b.n+1):
            f=C.chebval(w,I[q]); g=2*C.chebval(w,C.chebder(I[q])); h=4*C.chebval(w,C.chebder(I[q],2)); fx=2*x*g; fxx=2*g+4*x*x*h; ft=2*g
            def add(p,S,Sx,Sy,Sxx,Sxy,Syy,j):
                t=J[:,p,:,j]; t[:,0]+=f*S; t[:,1]+=fx*S+f*Sx; t[:,2]+=f*Sy; t[:,4]+=fxx*S+2*fx*Sx+f*Sxx; t[:,5]+=fx*Sy+f*Sxy; t[:,7]+=ft*S+f*Syy; 
            def addz(p,Sz,Sxz,Szz,S,j):
                t=J[:,p,:,j]; t[:,3]+=f*Sz; t[:,6]+=fx*Sz+f*Sxz; t[:,9]+=ft*S+f*Szz
            i=1+o; m=b.n+1
            for p,j in ((0,q),(10,4*m+q)): add(p,i,o,o,o,o,o,j); addz(p,o,o,o,i,j)
            add(PI[0,1],x,i,o,o,o,o,m+q); addz(PI[0,1],o,o,o,x,m+q); add(PI[0,2],o,o,i,o,o,o,m+q); addz(PI[0,3],i,o,o,o,m+q)
            for a in (1,2,3): add(PI[a,a],i,o,o,o,o,o,2*m+q); addz(PI[a,a],o,o,o,i,2*m+q)
            j=3*m+q; add(PI[1,1],x*x,2*x,o,2*i,o,o,j); addz(PI[1,1],o,o,o,x*x,j); add(PI[1,2],o,o,x,o,i,o,j); addz(PI[1,3],x,i,o,o,j); add(PI[2,2],o,o,o,o,o,2*i,j); addz(PI[3,3],o,o,2*i,o,j)
        return J
    def pts(b,nr,nt):
        r,w=np.polynomial.legendre.leggauss(nr); r=np.append((r+1)/2,1.); w=np.append(w/2,.3/nr**2); return np.stack([r,0*r,0*r],1),np.sqrt(w)
    def bd(b,m): return np.array([[1.,0,0]])
class Solver:
    def __init__(S,B,M=0,over=3,delta=.05,wh=3.,damp=.7,parity=False,mask=None):
        S.B=B; S.M=M; n=B.n; S.Y,S.w=B.pts(n+over,(n+over+2)//2+1); S.J=B.jets(S.Y); S.nf=S.J.shape[1]; S.Yb=B.bd(n//2+3); S.Jb=B.jets(S.Yb)[:,:10,0]; S.delta=delta; S.wh=wh; S.marq=False
        S.nt=1 if M==0 else 3*M+3+(3*M+3)%2; S.nm=2*M+1; S.F=S.four(np.arange(S.nt)*2*np.pi/S.nt); S.N=B.N*S.nm+(M>0); S.over=over
        S.md=np.array([0]+[m for m in range(1,M+1) for _ in (0,1)]); S.sc=np.outer(.75**S.md,damp**B.deg).ravel(); S.rows=B.rows
        ma=np.ones((S.nm,B.N),bool)
        if parity:                                    # half-period shift: phi odd, metric even
            o=np.arange(B.N)>=4*(B.n+1); ma=np.where((S.md%2==1)[:,None],o[None],~o[None])
        S.ma=ma.ravel()
        if M: S.sc=np.append(S.sc,.3); S.ma=np.append(S.ma,True)
        S.Jf=None
    def four(S,t):
        F=[np.ones_like(t)],[0*t],[0*t]
        for m in range(1,S.M+1):
            F[0].extend([np.cos(m*t),np.sin(m*t)]); F[1].extend([-m*np.sin(m*t),m*np.cos(m*t)]); F[2].extend([-m*m*np.cos(m*t),-m*m*np.sin(m*t)])
        return [np.array(f).T for f in F]
    def split(S,u): return (u[:S.B.N*S.nm].reshape(S.nm,S.B.N),u[-1] if S.M else 0.)
    def U(S,u,J=None,F=None):
        """jets [nt*P, nf*15]"""
        J=S.J if J is None else J; F=S.F if F is None else F; c,om=S.split(u); a=[f@c for f in F]; P=J.shape[0]; nt=len(a[0])
        o=np.zeros((nt,P,S.nf,15)); o[...,:10]=np.einsum('pfjn,tn->tpfj',J,a[0],optimize=True)
        if S.M: o[...,10:14]=om*np.einsum('pfjn,tn->tpfj',J[:,:,:4],a[1],optimize=True); o[...,14]=om**2*np.einsum('pfn,tn->tpf',J[:,:,0],a[2],optimize=True)
        return o.reshape(nt*P,-1)
    def chain(S,D,u,J=None,F=None):
        """D[t*P,r,nf*15] -> derivative matrix [t*P*r, N]"""
        J=S.J if J is None else J; F=S.F if F is None else F; c,om=S.split(u); P=J.shape[0]; nt=len(F[0]); r=D.shape[1]; D=D.reshape(nt,P,r,S.nf,15); N=S.B.N
        A=np.empty((nt*P*r,S.N)); JJ=J.reshape(P,-1,N)
        c0=np.matmul(D[...,:10].reshape(nt,P,r,-1),JJ[None])
        if S.M:
            c1=np.matmul(D[...,10:14].reshape(nt,P,r,-1),J[:,:,:4].reshape(P,-1,N)[None]); c2=np.matmul(D[...,14],J[:,:,0][None])
            A[:,-1]=(np.einsum('tprn,tn->tpr',c1,F[1]@c)+2*om*np.einsum('tprn,tn->tpr',c2,F[2]@c)).ravel()
            for m in range(S.nm): A[:,m*N:(m+1)*N]=(c0*F[0][:,m][:,None,None,None]+om*c1*F[1][:,m][:,None,None,None]+om**2*c2*F[2][:,m][:,None,None,None]).reshape(-1,N)
        else: A[:]=c0.reshape(-1,N)
        return A
    def G(S,u,J0,F=None):
        F=S.F if F is None else F; a=F[0]@S.split(u)[0]; y=np.einsum('pfn,tn->tpf',J0[:,:10],a).reshape(-1,10); g=np.zeros((len(y),4,4))
        for i,(p,q) in enumerate(PAIR): g[:,p,q]=g[:,q,p]=y[:,i]
        return g
    def ok(S,u):
        if not np.isfinite(u).all() or (S.M and not .3<u[-1]<60): return False
        e=np.linalg.eigvalsh(S.G(u,S.J[:,:,0])); return bool((e[:,0]<-1e-4).all() and (e[:,1]>1e-4).all())
    def bq(S,u):
        g=S.G(u,S.Jb); F=np.tile(np.hstack([np.zeros((len(S.Yb),1)),S.Yb]),(S.nt,1)); v=np.linalg.solve(g,F[...,None])[...,0]; return np.einsum('pa,pa->p',v,F),v
    def res(S,u):
        R=val(S.U(u),0)[:,S.rows]*np.tile(S.w,S.nt)[:,None]/np.sqrt(S.nt); q,_=S.bq(u); return R,np.maximum(q+S.delta,0)*S.wh/np.sqrt(len(q))
    def merit(S,u,ex=None):
        if not S.ok(u): return np.inf
        R,h=S.res(u); return np.sqrt((R**2).sum()+(h**2).sum()+(ex(S,u,False)[0]@ex(S,u,False)[0] if ex else 0))
    def fine(S,u):
        if S.Jf is None: S.Yf,S.wf=S.B.pts(S.B.n+S.over+4,(S.B.n+S.over+6)//2+2); S.Jf=S.B.jets(S.Yf); S.tf=np.arange(S.nt+6 if S.M else 1)*2*np.pi/(S.nt+6)+.1
        F=S.four(S.tf); R=val(S.U(u,S.Jf,F),0)[:,S.rows]*np.tile(S.wf,len(S.tf))[:,None]/np.sqrt(len(S.tf)); return np.sqrt((R**2).sum())
    def system(S,u,ex=None):
        R,D=lin(S.U(u),0); w=np.tile(S.w,S.nt)/np.sqrt(S.nt); A=[S.chain(D[:,S.rows]*w[:,None,None],u)]; b=[(R[:,S.rows]*w[:,None]).ravel()]
        q,v=S.bq(u); act=np.where(q+S.delta>0)[0]
        if len(act):
            nb_=len(S.Yb); s=S.wh/np.sqrt(len(q)); dq=np.zeros((len(act),S.N))
            for i,(a,e) in enumerate(PAIR):
                k=-(1 if a==e else 2)*(v[act,a]*v[act,e]); L=S.Jb[act%nb_,i]; dq[:,:S.B.N*S.nm]+=(k[:,None,None]*S.F[0][act//nb_][:,:,None]*L[:,None,:]).reshape(len(act),-1)
            A.append(dq*s); b.append((q[act]+S.delta)*s)
        if ex: r,E=ex(S,u,True); A.append(E); b.append(r)
        return np.vstack(A),np.concatenate(b)
    def newton(S,u,it=40,tol=1e-11,stall=8,ex=None,verbose=False,lam=None):
        m=S.merit(u,ex); H=[m]; lam=lam or 1e-3*min(m,1); 
        if not np.isfinite(m): return u,H
        for k in range(it):
            A,b=S.system(u,ex); ix=np.where(S.ma)[0]; A=A[:,ix]; sc=S.sc[ix] if not S.marq else 1/np.sqrt((A*A).sum(0)*S.w.size**-0+1e-2); A=A*sc; K=A.T@A; g=A.T@b; ok=False; dg=np.arange(len(ix))
            for t in range(10):
                l=max(lam,1e-6); Q=K.copy(); Q[dg,dg]+=l*l
                try: d=np.linalg.solve(Q,g)
                except np.linalg.LinAlgError: lam=l*5; continue
                if lam<3e-5: d+=np.linalg.solve(Q,A.T@(b-A@d))     # refinement
                un=u.copy(); un[ix]-=sc*d; mn=S.merit(un,ex)
                if mn<m*(1-1e-4): ok=True; break
                lam=l*5
            if not ok: break
            lam*=.2 if mn<.5*m else .5; u=un; m=mn; H.append(m)
            if verbose: print(k,'%.3e lam %.1e |d| %.1e'%(m,lam,np.linalg.norm(sc*d)),'om %.4f'%u[-1] if S.M else '',flush=True)
            if m<tol or (len(H)>stall and H[-1]>.8*H[-stall]): break
        return u,H
    def fit(S,fun,om=None):
        """fun(theta,Y)->G[P,4,4] (or [P,11] fields)"""
        t=np.arange(S.nt)*2*np.pi/S.nt; A=S.J[:,:,0].reshape(-1,S.B.N); L=np.linalg.pinv(A,rcond=1e-12); a=[]
        for th in t:
            G=fun(th,S.Y); y=G if G.shape[1:]==(S.nf,) else np.stack([G[:,p,q] for p,q in PAIR]+[0*G[:,0,0]]*(S.nf-10),1); a.append(L@y.ravel())
        c=np.linalg.pinv(S.F[0])@np.array(a); u=c.ravel(); return np.append(u,om) if S.M else u
def lift(S,T,u):
    c,om=S.split(u); ix={T.B.key(j):j for j in range(T.B.N)}; o=np.zeros((T.nm,T.B.N))
    for j in range(S.B.N): o[:min(S.nm,T.nm),ix[S.B.key(j)]]=c[:min(S.nm,T.nm),j]
    o=o.ravel(); return np.append(o,om) if T.M else o
def diagcone(c,a):
    """-ds^2+sum a_i^2(dy_i+c_i y_i ds)^2; Kasner c_i=1-p_i; flat c=1"""
    def f(th,Y):
        G=np.zeros((len(Y),4,4)); G[:,0,0]=-1
        for i in range(3): t=np.zeros((len(Y),4)); t[:,0]=c[i]*Y[:,i]; t[:,i+1]=1; G+=a[i]**2*np.einsum('pa,pb->pab',t,t)
        return G
    return f
def kas(u): D=1+u+u*u; return np.array([-u,1+u,u*(1+u)])/D
def center(S,u,nt=64):
    """scale-free curvature at y=0: X(s)=Riem^2 tau^4/16 (Kasner: trQ^2/... constant), tau proper time to O; returns X on a uniform s grid"""
    J=S.B.jets(np.zeros((1,3))); t=np.arange(nt)*2*np.pi/nt if S.M else np.zeros(1); F=S.four(t); U=S.U(u,J,F); K=val(U,1)[:,0]; a=np.sqrt(np.maximum(-U[:,0],0))
    if S.M:   # tau e^{-s}: solves f'+f=a with f periodic
        k=np.fft.fftfreq(nt,1/nt)*u[-1]; f=np.fft.ifft(np.fft.fft(a)/(1+1j*k)).real
    else: f=a
    return K*f**4
if __name__=='__main__':
    import time
    for gname in GR: print(gname,len(GR[gname]),[Cub(n,gname).N for n in (4,6,8)],end='; ')
    print()
    for gname in ('D2h','D2'):
        S=Solver(Cub(6,gname)); 
        for uu in (1.,1.7,3.):
            p=kas(uu); u=S.fit(diagcone(1-p,1.3/np.maximum(1-p,.3)**1)); print(gname,uu,'merit %.1e q %.2f'%(S.merit(u),S.bq(u)[0].max()),'pts',len(S.w),'N',S.N,'X %.6f'%center(S,u)[0],'8*... -p1p2p3 = %.6f'%(-p.prod()))
    # derivative test of system including omega
    S=Solver(Axi(4),M=2); rng=np.random.default_rng(0); u=S.fit(diagcone([1,1,1],[1.3]*3),2.); u=u+.02*rng.normal(size=S.N); A,b=S.system(u); d=rng.normal(size=S.N); h=1e-6; f=lambda v:np.concatenate([x.ravel() for x in S.res(v)])[:len(S.w)*S.nt*7]
    print('jacobian check',np.abs((f(u+h*d)-f(u-h*d))/(2*h)-(A@d)[:len(S.w)*S.nt*7]).max(),np.abs(A@d).max())
    # Kasner with an s-periodic reparametrization s->s+eps cos(om s): exact echoing gauge
    B=Axi(6); S=Solver(B,M=4); p=kas(1.); t=time.time()
    u=S.fit(diagcone([1/3,1/3,4/3],[2.9,2.9,1.]),3.); print('Kasner axi merit %.1e'%S.merit(u)); v=u+.03*rng.normal(size=S.N)*S.sc; print('start %.1e'%S.merit(v)); v,H=S.newton(v,it=15,verbose=True); X=center(S,v); print('X mean %.6f std %.1e'%(X.mean(),X.std()),'%.1fs'%(time.time()-t),'fine %.1e'%S.fine(v))
