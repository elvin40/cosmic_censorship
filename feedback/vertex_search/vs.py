"""Axisymmetric homothetic vacuum metrics g=e^{2s} G(y), K=d_s, y in the unit ball, G polynomial.
Center and axis regular by the basis; the past cone N lies inside the ball if the unit sphere is spacelike
(q=g^{-1}(dF,dF)<0, F=(|y|^2-1)/2), so smoothness at N is built in. Gauss-Newton on Ric=0 with de Donder condition on the step."""
import numpy as np, numba as nb
from numpy.polynomial import chebyshev as C
nb.set_num_threads(1)
PAIR=[(a,b) for a in range(4) for b in range(a,4)]          # index order s,x,y,z = 0,1,2,3
PI={p:i for i,p in enumerate(PAIR)}; PI.update({(b,a):i for (a,b),i in list(PI.items())})
SP=[(a,b) for a in range(3) for b in range(a,3)]            # second spatial derivatives
# structure: (list of (metric pair, coefficient poly c0+... in x,y given as function returning jets), extra degree)
def _S(k,x):
    """jets (value,d_x,d_y,d_xx,d_xy,d_yy) at y=0 of structure factor for each metric pair"""
    o=0*x; I=o+1
    X=(x,I,o,o,o,o); Y=(o,o,I,o,o,o); one=(I,o,o,o,o,o)
    XX=(x*x,2*x,o,2*I,o,o); XY=(o,o,x,o,I,o); YY=(o,o,o,o,o,2*I)
    neg=lambda t:tuple(-u for u in t); add=lambda t,u,c:tuple(p+c*q for p,q in zip(t,u)); s2=lambda t:tuple(2*u for u in t)
    return {0:[((0,0),one)],1:[((0,3),one)],2:[((3,3),one)],3:[((0,1),X),((0,2),Y)],4:[((1,3),X),((2,3),Y)],
      5:[((1,1),one),((2,2),one)],6:[((1,1),XX),((1,2),XY),((2,2),YY)],
      7:[((0,1),Y),((0,2),neg(X))],8:[((1,3),Y),((2,3),neg(X))],
      9:[((1,1),s2(XY)),((1,2),add(YY,XX,-1)),((2,2),neg(s2(XY)))]}[k]
DEG=[0,0,0,1,1,0,2,1,1,2]
class Basis:
    def __init__(b,n,twist=False):
        b.n=n; b.twist=twist; b.st=list(range(10 if twist else 7)); b.dof=[]
        for k in b.st:
            m=n-DEG[k]; b.dof+=[(k,a,c) for c in range(m//2+1) for a in range(m-2*c+1)]
        b.N=len(b.dof)
    def jets(b,x,z):
        """J[point, jet(10 pairs x (1+3+6)), dof]"""
        n=b.n; w=2*x*x-1; P=len(x)
        I=np.eye(n+1); T=lambda v,d:np.array([C.chebval(v,C.chebder(I[i],d) if d else I[i]) for i in range(n+1)])
        Tz=[T(z,d) for d in range(3)]; Tw=[T(w,0),2*T(w,1),4*T(w,2)]
        J=np.zeros((P,10,10,b.N))
        for j,(k,a,c) in enumerate(b.dof):
            f=Tz[0][a]*Tw[0][c]; fz=Tz[1][a]*Tw[0][c]; fw=Tz[0][a]*Tw[1][c]
            fzz=Tz[2][a]*Tw[0][c]; fzw=Tz[1][a]*Tw[1][c]; fww=Tz[0][a]*Tw[2][c]
            fx=2*x*fw; fxx=2*fw+4*x*x*fww; fyy=2*fw; fxz=2*x*fzw
            for pr,(S,Sx,Sy,Sxx,Sxy,Syy) in _S(k,x):
                q=J[:,PI[pr],:,j]
                q[:,0]+=f*S; q[:,1]+=fx*S+f*Sx; q[:,2]+=f*Sy; q[:,3]+=fz*S
                q[:,4]+=fxx*S+2*fx*Sx+f*Sxx; q[:,5]+=fx*Sy+f*Sxy; q[:,6]+=fxz*S+fz*Sx
                q[:,7]+=fyy*S+f*Syy; q[:,8]+=fz*Sy; q[:,9]+=fzz*S
        return J.reshape(P,100,b.N)
SGN=[]
@nb.njit(cache=True,error_model='numpy')
def unpack(j,g,d,h):
    # j[10*pair+jet]; g[a,b], d[c,a,b]=d_c g_ab, h[c,e,a,b]
    p=0
    for a in range(4):
        for b in range(a,4):
            q=10*p; p+=1
            v=j[q]; g[a,b]=g[b,a]=v
            d[0,a,b]=d[0,b,a]=2*v; h[0,0,a,b]=h[0,0,b,a]=4*v
            for c in range(3):
                e=j[q+1+c]; d[c+1,a,b]=d[c+1,b,a]=e
                h[0,c+1,a,b]=h[0,c+1,b,a]=h[c+1,0,a,b]=h[c+1,0,b,a]=2*e
            r=4
            for c in range(3):
                for f in range(c,3):
                    e=j[q+r]; r+=1
                    h[c+1,f+1,a,b]=h[c+1,f+1,b,a]=h[f+1,c+1,a,b]=h[f+1,c+1,b,a]=e
@nb.njit(cache=True,error_model='numpy')
def inv4(g):
    n=4; A=g.copy(); B=np.zeros_like(g)
    for i in range(n): B[i,i]=1
    for i in range(n):
        p=i
        for k in range(i+1,n):
            if abs(A[k,i].real)>abs(A[p,i].real): p=k
        if p!=i:
            for k in range(n):
                t=A[i,k];A[i,k]=A[p,k];A[p,k]=t; t=B[i,k];B[i,k]=B[p,k];B[p,k]=t
        v=1/A[i,i]
        for k in range(n): A[i,k]*=v; B[i,k]*=v
        for m in range(n):
            if m!=i:
                f=A[m,i]
                for k in range(n): A[m,k]-=f*A[i,k]; B[m,k]-=f*B[i,k]
    return B
@nb.njit(cache=True,error_model='numpy')
def chris(G,d):
    lo=np.zeros_like(d)       # lo[e,a,b]=Gamma_{e,ab}
    for e in range(4):
        for a in range(4):
            for b in range(4): lo[e,a,b]=(d[a,e,b]+d[b,e,a]-d[e,a,b])/2
    up=np.zeros_like(d)
    for c in range(4):
        for e in range(4):
            for a in range(4):
                for b in range(4): up[c,a,b]+=G[c,e]*lo[e,a,b]
    return lo,up
@nb.njit(cache=True,error_model='numpy')
def ricci(j,out):
    g=np.zeros((4,4),j.dtype); d=np.zeros((4,4,4),j.dtype); h=np.zeros((4,4,4,4),j.dtype)
    unpack(j,g,d,h); G=inv4(g); lo,up=chris(G,d)
    k=0
    for a in range(4):
        for b in range(a,4):
            s=j[0]*0
            for c in range(4):
                for e in range(4):
                    # R_{c a e b} g^{ce}: R_{cabe} from second derivatives + Gamma Gamma
                    t=(h[a,e,c,b]+h[c,b,a,e]-h[c,e,a,b]-h[a,b,c,e])/2
                    for f in range(4): t+=lo[f,a,e]*up[f,c,b]-lo[f,c,e]*up[f,a,b]
                    s+=G[c,e]*t
            out[k]=s; k+=1
@nb.njit(cache=True,error_model='numpy')
def gauge(j,G,up0,out):
    """g0^{bc}(Gamma^a_bc(g)-Gamma0): linear in the perturbation at g=g0 when differentiated"""
    g=np.zeros((4,4),j.dtype); d=np.zeros((4,4,4),j.dtype); h=np.zeros((4,4,4,4),j.dtype)
    unpack(j,g,d,h); Gi=inv4(g); lo,up=chris(Gi,d)
    for a in range(4):
        s=j[0]*0
        for b in range(4):
            for c in range(4): s+=G[b,c]*(up[a,b,c]-up0[a,b,c])
        out[a]=s
@nb.njit(cache=True,error_model='numpy')
def linearize(U):
    """U[P,100] -> Ric[P,10], dRic[P,10,100], dgauge[P,4,100]"""
    P=U.shape[0]; R=np.zeros((P,10)); D=np.zeros((P,10,100)); E=np.zeros((P,4,100)); eps=1e-30
    o=np.zeros(10,np.complex128); q=np.zeros(4,np.complex128)
    for p in range(P):
        j=U[p].astype(np.complex128)
        g=np.zeros((4,4),j.dtype); d=np.zeros((4,4,4),j.dtype); h=np.zeros((4,4,4,4),j.dtype)
        unpack(j,g,d,h); G=inv4(g); lo,up=chris(G,d)
        ricci(j,o); R[p]=o.real
        for k in range(100):
            j[k]+=1j*eps; ricci(j,o); D[p,:,k]=o.imag/eps
            if k%10<4:
                gauge(j,G,up,q); E[p,:,k]=q.imag/eps
            j[k]=U[p,k]
    return R,D,E
@nb.njit(cache=True,error_model='numpy')
def ricci_all(U):
    R=np.zeros((U.shape[0],10))
    for p in range(U.shape[0]): ricci(U[p],R[p])
    return R
def nodes(nr,nt):
    r=np.polynomial.legendre.leggauss(nr); t=np.polynomial.legendre.leggauss(nt)
    r_=(r[0]+1)/2; r_=np.append(r_,1.); wr=np.append(r[1]/2*r_[:-1]**2,0.3/nr**2)
    R,U=np.meshgrid(r_,t[0],indexing='ij'); W=np.outer(wr,t[1])/2*3
    return (R*np.sqrt(1-U**2)).ravel(),(R*U).ravel(),np.sqrt(W).ravel()
TF=[0,1,3,4,6,7,9]   # nonzero Ricci pairs without twist: ss sx sz xx xz yy zz
def full(j):
    g=np.zeros((len(j),4,4)); 
    for i,(a,b) in enumerate(PAIR): g[:,a,b]=g[:,b,a]=j[:,10*i]
    return g
class Solver:
    def __init__(S,n,twist=False,over=3,wg=0.05,delta=0.06,wh=3.):
        S.B=Basis(n,twist); S.x,S.z,S.w=nodes(n+over,n+over+1); S.J=S.B.jets(S.x,S.z); S.rows=list(range(10)) if twist else TF
        nt=n+over+3; u=np.polynomial.legendre.leggauss(nt)[0]; u=np.concatenate([[-1],u,[1]])
        S.bx,S.bz=np.sqrt(1-u*u),u; S.Jb=S.B.jets(S.bx,S.bz); S.wg=wg; S.delta=delta; S.wh=wh; S.n=n
        x,z=S.x,S.z; P=len(x); f=[]
        for a,v in ((0,1+0*x),(0,z),(1,x),(3,1+0*x),(3,z))+(((2,x),) if twist else ()):
            q=np.zeros((P,4)); q[:,a]=v; f.append(q)
        S.src=np.array(f)                                     # allowed (affine) gauge sources
        S.gr=[0,1,2,3] if twist else [0,1,3]
        xf,zf,S.wf=nodes(n+over+5,n+over+6); S.Jf=S.B.jets(xf,zf); S.xf,S.zf=xf,zf
    def bq(S,c):
        g=full(S.Jb@c); Gi=np.linalg.inv(g); F=np.stack([0*S.bx,S.bx,0*S.bx,S.bz],1)
        v=np.einsum('pab,pb->pa',Gi,F); return np.einsum('pa,pa->p',v,F),v
    def ok(S,c):
        e=np.linalg.eigvalsh(full(S.J@c)); return (e[:,0]<0).all() and (e[:,1]>0).all() and np.isfinite(c).all()
    def merit(S,c):
        if not S.ok(c): return np.inf
        R=ricci_all(S.J@c)[:,S.rows]*S.w[:,None]; q,_=S.bq(c); h=np.maximum(q+S.delta,0)*S.wh/np.sqrt(len(q))
        return np.sqrt((R**2).sum()+(h**2).sum())
    def fine(S,c): 
        R=ricci_all(S.Jf@c)[:,S.rows]*S.wf[:,None]; return np.sqrt((R**2).sum())
    def system(S,c):
        R,D,E=linearize(S.J@c); w=S.w
        A=np.einsum('pak,pkj->paj',D[:,S.rows],S.J)*w[:,None,None]; b=-R[:,S.rows]*w[:,None]
        Ag=np.einsum('pak,pkj->paj',E[:,S.gr],S.J)*w[:,None,None]*S.wg
        As=-np.transpose(S.src,(1,2,0))[:,S.gr]*w[:,None,None]*S.wg
        q,v=S.bq(c); act=q+S.delta>0; m=S.B.N; ns=S.src.shape[0]
        rows=[np.hstack([A.reshape(-1,m),np.zeros((A.shape[0]*A.shape[1],ns))]),np.hstack([Ag.reshape(-1,m),As.reshape(-1,ns)])]
        rhs=[b.ravel(),np.zeros(Ag.shape[0]*Ag.shape[1])]
        if act.any():
            Jb=S.Jb.reshape(len(q),10,10,m)[act][:,:,0]; dq=np.zeros((act.sum(),m))
            for i,(a,e) in enumerate(PAIR): dq-=(1 if a==e else 2)*(v[act][:,a]*v[act][:,e])[:,None]*Jb[:,i]
            s=S.wh/np.sqrt(len(q)); rows.append(np.hstack([dq*s,np.zeros((act.sum(),ns))])); rhs.append(-(q[act]+S.delta)*s)
        return np.vstack(rows),np.concatenate(rhs)
    def newton(S,c,it=40,tol=1e-12,lam=0.,verbose=False,stall=8,extra=None):
        m=S.merit(c); hist=[m]; lam=lam or 1e-3*min(m,1)
        for k in range(it):
            A,b=S.system(c)
            if extra is not None:
                Ae,be=extra(S,c); A=np.vstack([A,np.hstack([Ae,np.zeros((len(Ae),A.shape[1]-Ae.shape[1]))])]); b=np.append(b,be)
            H=A.T@A if lam>3e-6 else None
            ok=False
            for t in range(9):
                if H is not None and lam>3e-6: d=np.linalg.solve(H+lam**2*np.eye(len(H)),A.T@b)
                else:
                    U,s,Vt=np.linalg.svd(A,full_matrices=False); d=Vt.T@((U.T@b)*s/(s*s+max(lam,1e-10*s[0])**2))
                    H=None if lam<=3e-6 else A.T@A
                cn=c+d[:S.B.N]; mn=S.merit(cn)
                if extra is not None: mn=np.hypot(mn,np.linalg.norm(extra(S,cn)[1])); 
                m0=m if extra is None else np.hypot(m,np.linalg.norm(extra(S,c)[1]))
                if mn<m0*(1-1e-4): ok=True; break
                lam=max(lam*5,1e-9)
            if not ok: break
            c=cn; m=S.merit(c); lam=lam*0.2 if mn<0.5*m0 else lam*0.5; hist.append(mn)
            if verbose: print(k,f'{mn:.3e} lam {lam:.1e} |d| {np.linalg.norm(d):.2e} mu {np.abs(d[S.B.N:]).max():.1e}')
            if mn<tol: break
            if len(hist)>stall and hist[-1]>0.8*hist[-stall]: break
        return c,hist
    def fit(S,fun):
        """least-squares coefficients of a metric function fun(x,z)->G[p,4,4] (Cartesian components at y=0)"""
        G=fun(S.x,S.z); y=np.stack([G[:,a,b] for a,b in PAIR],1); A=S.J.reshape(len(S.x),10,10,-1)[:,:,0]
        if not hasattr(S,'pinv'): S.pinv=np.linalg.pinv(A.reshape(-1,S.B.N),rcond=1e-13)
        return S.pinv@y.ravel()
def cone(cz,cr,az,ar):
    """-ds^2+az^2(dz+cz z ds)^2+ar^2|dx+cr x ds|^2 : flat cz=cr=1; Kasner c=1-p"""
    def f(x,z):
        o=0*x; G=np.zeros((len(x),4,4)); th=[np.stack([1+o,o,o,o],1),ar*np.stack([cr*x,1+o,o,o],1),ar*np.stack([o,o,1+o,o],1),az*np.stack([cz*z,o,o,1+o],1)]
        for i,t in enumerate(th): G+=(-1 if i==0 else 1)*np.einsum('pa,pb->pab',t,t)
        return G
    return f
KAS=cone(4/3,1/3,0.75*1.35,3*1.35); FLAT=cone(1,1,1.3,1.3)
if __name__=='__main__':
    import time
    for tw in (False,True):
        S=Solver(4,tw); 
        for nm,f in (('Kasner',KAS),('flat',FLAT),('not vacuum',cone(1.2,.5,1.3,3))):
            c=S.fit(f); t=time.time(); A,b=S.system(c); s=np.linalg.svd(A,compute_uv=False)
            print(tw,nm,'dof',S.B.N,'merit %.2e'%S.merit(c),'q max %.3f'%S.bq(c)[0].max(),'small sv',s[-8:],'%.2fs'%(time.time()-t))
