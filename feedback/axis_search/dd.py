"""Domain decomposition: a disc |y|<r0 (contains the elliptic part near the center) and shell sectors r in [r_i,r_{i+1}], mu=cos(theta) in [m_j,m_{j+1}].
Regular at axis and center by structure factors; C^1 matching of all metric components at each interface; outer boundary spacelike (outflow), so no condition there or at N."""
import sys; sys.path.insert(0,'<repo>/feedback/vertex_search')
from inv import *; from vs import _S
class DD:
    def __init__(b,n,rs,ms,nr,nm,twist=True):
        """disc degree n; radii rs=[r0,..,1]; ms=[-1,..,1]; nr,nm degrees in each shell element"""
        b.twist=twist; b.st=list(range(10 if twist else 7)); b.rs,b.ms=rs,ms; b.nr,b.nm=nr,nm; b.D=Basis(n,twist); b.n=n
        b.el=[('d',)]+[('s',i,j) for i in range(len(rs)-1) for j in range(len(ms)-1)]; m=len(b.st)*(nr+1)*(nm+1); b.off=[0]+[b.D.N+m*k for k in range(len(b.el))]; b.N=b.off[-1]; b.sd=[(k,a,c) for k in b.st for a in range(nr+1) for c in range(nm+1)]
    def ej(b,e,x,z):
        """jets of element e, P x 100 x (its dofs)"""
        if e==0:
            r0=b.rs[0]*1.0; J=b.D.jets(x/r0,z/r0).reshape(len(x),10,10,-1).copy(); s=np.array([0,1,1,1,2,2,2,2,2,2]); return (J/r0**s[None,None,:,None]).reshape(len(x),100,-1)
        _,i,j=b.el[e]; r=np.sqrt(x*x+z*z); w=x*x; mu=z/r; a0,a1,m0,m1=b.rs[i],b.rs[i+1],b.ms[j],b.ms[j+1]
        def T(v,n,s): I=np.eye(n+1); return [np.array([C.chebval(v,C.chebder(I[q],d) if d else I[q]) for q in range(n+1)])*s**d for d in range(3)]
        R=T((2*r-a0-a1)/(a1-a0),b.nr,2/(a1-a0)); M=T((2*mu-m0-m1)/(m1-m0),b.nm,2/(m1-m0))
        rz,rw=z/r,.5/r; mz,mw=w/r**3,-z/(2*r**3); rzz,rzw,rww=w/r**3,-z/(2*r**3),-.25/r**3; mzz,mzw,mww=-3*z*w/r**5,1/r**3-1.5*w/r**5,.75*z/r**5
        P=len(x); J=np.zeros((P,10,10,len(b.sd)))
        for q,(k,a,c) in enumerate(b.sd):
            f=R[0][a]*M[0][c]; fr=R[1][a]*M[0][c]; fm=R[0][a]*M[1][c]; frr=R[2][a]*M[0][c]; frm=R[1][a]*M[1][c]; fmm=R[0][a]*M[2][c]
            fz=fr*rz+fm*mz; fw=fr*rw+fm*mw; fzz=frr*rz*rz+2*frm*rz*mz+fmm*mz*mz+fr*rzz+fm*mzz; fzw=frr*rz*rw+frm*(rz*mw+rw*mz)+fmm*mz*mw+fr*rzw+fm*mzw; fww=frr*rw*rw+2*frm*rw*mw+fmm*mw*mw+fr*rww+fm*mww
            fx=2*x*fw; fxx=2*fw+4*x*x*fww; fyy=2*fw; fxz=2*x*fzw
            for pr,(S,Sx,Sy,Sxx,Sxy,Syy) in _S(k,x):
                t=J[:,PI[pr],:,q]
                t[:,0]+=f*S; t[:,1]+=fx*S+f*Sx; t[:,2]+=f*Sy; t[:,3]+=fz*S; t[:,4]+=fxx*S+2*fx*Sx+f*Sxx; t[:,5]+=fx*Sy+f*Sxy; t[:,6]+=fxz*S+fz*Sx
                t[:,7]+=fyy*S+f*Syy; t[:,8]+=fz*Sy; t[:,9]+=fzz*S
        return J.reshape(P,100,-1)
    def which(b,x,z):
        r=np.sqrt(x*x+z*z); mu=np.divide(z,r,out=np.zeros_like(r),where=r>0); e=np.zeros(len(x),int); i=np.clip(np.searchsorted(b.rs,r)-1,0,len(b.rs)-2); j=np.clip(np.searchsorted(b.ms,mu)-1,0,len(b.ms)-2); s=r>b.rs[0]; e[s]=1+(i*(len(b.ms)-1)+j)[s]; return e
    def jets(b,x,z):
        x,z=np.asarray(x,float),np.asarray(z,float); e=b.which(x,z); J=np.zeros((len(x),100,b.N))
        for q in np.unique(e): k=np.where(e==q)[0]; J[np.ix_(k,np.arange(100),np.arange(b.off[q],b.off[q+1]))]=b.ej(q,x[k],z[k])
        return J
    def nodes(b,ov=3):
        X,Z,W=[],[],[]; x,z,w=nodes(b.n+ov,b.n+ov+1); k=(x*x+z*z)<1-1e-9; r0=b.rs[0]; X.append(x[k]*r0);Z.append(z[k]*r0);W.append(w[k]*r0**1.5)
        gr,wr=np.polynomial.legendre.leggauss(b.nr+ov); gm,wm=np.polynomial.legendre.leggauss(b.nm+ov)
        for _,i,j in b.el[1:]:
            a0,a1,m0,m1=b.rs[i],b.rs[i+1],b.ms[j],b.ms[j+1]; r=(a0+a1)/2+(a1-a0)/2*gr; u=wr*(a1-a0)/2*r*r
            if a1==1.: r=np.append(r,1.); u=np.append(u,u.min())
            mu=(m0+m1)/2+(m1-m0)/2*gm; v=wm*(m1-m0)/2; R,Mu=np.meshgrid(r,mu,indexing='ij'); X.append((R*np.sqrt(1-Mu**2)).ravel()); Z.append((R*Mu).ravel()); W.append(np.sqrt(1.5*np.outer(u,v)).ravel())
        return np.concatenate(X),np.concatenate(Z),np.concatenate(W)
    def jumps(b):
        rows=[]; ns=len(b.ms)-1; nk=10; idx=[10*p+q for p in range(10) for q in (0,1,3)]
        def add(e1,e2,x,z):
            M=np.zeros((len(x),30,b.N)); M[:,:,b.off[e1]:b.off[e1+1]]=b.ej(e1,x,z)[:,idx]; M[:,:,b.off[e2]:b.off[e2+1]]-=b.ej(e2,x,z)[:,idx]; M=M.reshape(-1,b.N)/np.sqrt(len(x)); rows.append(M[np.abs(M).max(1)>1e-13])
        for i in range(len(b.rs)-1):
            for j in range(ns):
                g=np.polynomial.legendre.leggauss(b.nm+3)[0]; mu=(b.ms[j]+b.ms[j+1])/2+(b.ms[j+1]-b.ms[j])/2*g; r=b.rs[i]; add(1+i*ns+j,0 if i==0 else 1+(i-1)*ns+j,r*np.sqrt(1-mu**2),r*mu)
                if j: 
                    g=np.polynomial.legendre.leggauss(b.nr+3)[0]; r=(b.rs[i]+b.rs[i+1])/2+(b.rs[i+1]-b.rs[i])/2*g; m=b.ms[j]; add(1+i*ns+j-1,1+i*ns+j,r*np.sqrt(1-m*m),r*m)
        return np.vstack(rows)
class BJ:
    '''jet matrix stored by element (block sparse)'''
    def __init__(j,b,x,z): e=b.which(x,z); j.b=b; j.P=len(x); j.bl=[(np.where(e==q)[0],q) for q in np.unique(e)]; j.bl=[(k,q,b.ej(q,x[k],z[k])) for k,q in j.bl]
    def __matmul__(j,c):
        U=np.zeros((j.P,100))
        for k,q,J in j.bl: U[k]=J@c[j.b.off[q]:j.b.off[q+1]]
        return U
    def con(j,D):
        '''D[P,a,100] -> P,a,N'''
        A=np.zeros((j.P,D.shape[1],j.b.N))
        for k,q,J in j.bl: A[np.ix_(k,np.arange(D.shape[1]),np.arange(j.b.off[q],j.b.off[q+1]))]=np.einsum('pak,pkj->paj',D[k],J)
        return A
class DSolver(Solver):
    def __init__(S,B,wj=3.,wg=0.05,delta=0.03,wh=3.):
        S.B=B; S.x,S.z,S.w=B.nodes(); S.J=BJ(B,S.x,S.z); twist=B.twist; S.rows=list(range(10)) if twist else TF; S.n=B.n
        u=np.concatenate([[-1.]]+[ (a+c)/2+(c-a)/2*np.polynomial.legendre.leggauss(B.nm+3)[0] for a,c in zip(B.ms[:-1],B.ms[1:])]+[[1.]]); S.bx,S.bz=np.sqrt(1-u*u),u; r=1-1e-12; S.Jb=B.jets(S.bx*r,S.bz*r); S.wg=wg;S.delta=delta;S.wh=wh
        x,z=S.x,S.z; P=len(x); f=[]
        for a,v in ((0,1+0*x),(0,z),(1,x),(3,1+0*x),(3,z))+(((2,x),) if twist else ()):
            q=np.zeros((P,4)); q[:,a]=v; f.append(q)
        S.src=np.array(f); S.gr=[0,1,2,3] if twist else [0,1,3]; S.M=B.jumps()*wj; S.wj=wj
        S.xf,S.zf,S.wf=B.nodes(6); S._Jf=None
    @property
    def Jf(S):
        return BJ(S.B,S.xf,S.zf)
    def merit(S,c): return np.hypot(Solver.merit(S,c),np.linalg.norm(S.M@c))
    def jump(S,c): return np.linalg.norm(S.M@c)/S.wj
    def system(S,c):
        R,D,E=linearize(S.J@c); w=S.w; m=S.B.N; ns=S.src.shape[0]; q,v=S.bq(c); act=q+S.delta>0
        nR=len(w)*len(S.rows); nG=len(w)*len(S.gr); nj=len(S.M); A=np.zeros((nR+nG+nj+act.sum(),m+ns)); b=np.zeros(len(A))
        A[:nR,:m]=(S.J.con(D[:,S.rows])*w[:,None,None]).reshape(-1,m); b[:nR]=(-R[:,S.rows]*w[:,None]).ravel()
        A[nR:nR+nG,:m]=(S.J.con(E[:,S.gr])*w[:,None,None]*S.wg).reshape(-1,m); A[nR:nR+nG,m:]=(-np.transpose(S.src,(1,2,0))[:,S.gr]*w[:,None,None]*S.wg).reshape(-1,ns)
        A[nR+nG:nR+nG+nj,:m]=S.M; b[nR+nG:nR+nG+nj]=-S.M@c
        if act.any():
            Jb=S.Jb.reshape(len(q),10,10,m)[act][:,:,0]; dq=np.zeros((act.sum(),m))
            for i,(a,e) in enumerate(PAIR): dq-=(1 if a==e else 2)*(v[act][:,a]*v[act][:,e])[:,None]*Jb[:,i]
            s=S.wh/np.sqrt(len(q)); A[-act.sum():,:m]=dq*s; b[-act.sum():]=-(q[act]+S.delta)*s
        return A,b
    def fitvals(S,G):
        y=np.stack([G[:,a,b] for a,b in PAIR],1).ravel(); sel=np.zeros((len(S.x),10,100)); sel[:,np.arange(10),10*np.arange(10)]=1; A=S.J.con(sel).reshape(-1,S.B.N); M=np.vstack([A,S.M]); return np.linalg.solve(M.T@M+1e-12*np.eye(S.B.N),M.T@np.concatenate([y,np.zeros(len(S.M))]))
    def fit(S,fun): return S.fitvals(fun(S.x,S.z))
if __name__=='__main__':
    import time; from adapt import metric
    t=time.time(); B=DD(6,[.5,1.],[-1,-.35,.35,1],5,5,True); S=DSolver(B); print('dof',B.N,'pts',len(S.x),'jumps',S.M.shape,'%.0fs'%(time.time()-t))
    rng=np.random.default_rng(0); c=rng.normal(size=B.N); h=1e-5; x=np.array([.5,.3,.8]);z=np.array([.6,-.8,.1]); U=B.jets(x,z)@c
    for k,(dx,dz) in ((1,(h,0)),(3,(0,h))): print('jet check',np.abs((B.jets(x+dx,z+dz)@c-B.jets(x-dx,z-dz)@c)[:,::10]/(2*h)-U[:,k::10]).max(),np.abs(((B.jets(x+dx,z+dz)+B.jets(x-dx,z-dz)-2*B.jets(x,z))@c)[:,::10]/h**2-U[:,{1:4,3:9}[k]::10]).max())
    for kind,p,al,ex in (('eps',.6,1.4,1.04),('j',2,1.4,1.04),('j',3,1.4,1.04)):
        c=S.fit(metric(kind,p,al,ex,3)[0]); m0=S.merit(c); t=time.time(); c,h=S.newton(c,it=8,stall=8); print(kind,p,'start %.1e'%m0,'end %.2e fine %.2e jump %.1e'%(h[-1],S.fine(c),S.jump(c)),{k:round(v,5) for k,v in summary(S,c).items()},'%.0fs'%(time.time()-t),flush=True)
