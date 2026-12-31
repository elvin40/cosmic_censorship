"""Direct solver for M=[[A,c],[r^T,0]], A = Dt/H - J + z, cyclic banded in time (half band p, blocks of g=p levels). Block LU with row pivoting inside pairs of neighboring blocks; the last block and H form the border. Iterative refinement."""
import numpy as np, scipy.linalg as sl
from scipy.linalg import lapack
class BLK:
    def __init__(s,S,H,J,c,r,z=0.,corner=0.):
        nx,nt,g=S.nx,S.nt,S.p; assert nt%g==0 and nt//g>=5; s.m=m=g*nx; s.N=N=nt//g; s.nt,s.nx=nt,nx; dt=complex if np.iscomplexobj(z) else float; s.dt=dt
        D=S.Dt.toarray()/H; I=np.eye(nx); s.c,s.r,s.J,s.DtH,s.z=c,r,J,S.Dt/H,z; n1=N-1; b=m+1; s.b=b
        s.getrf,s.trs,s.lasw=(lapack.zgetrf,sl.blas.ztrsm,None) if dt is complex else (lapack.dgetrf,sl.blas.dtrsm,None)
        bl=lambda i,j:np.kron(D[i*g:(i+1)*g,j*g:(j+1)*g],I).astype(dt)
        def dg(i):
            B=bl(i,i)
            for a in range(g): q=slice(a*nx,(a+1)*nx); B[q,q]+=z*I-J[i*g+a]
            return B
        C=c.reshape(N,m,1).astype(dt); R=r.reshape(N,1,m).astype(dt); Z=np.zeros((m,m),dt)
        E=lambda k:np.c_[bl(k,n1) if k in (0,n1-1) else Z,C[k]]; F=lambda k:np.r_[bl(n1,k) if k in (0,n1-1) else Z,R[k]]
        T=np.zeros((b,b),dt); T[:m,:m]=dg(n1); T[:m,m:]=C[n1]; T[m:,:m]=R[n1]; T[m,m]=corner
        A,B,Ek=dg(0),bl(0,1),E(0); F0,F1=F(0),F(1); s.st=[]
        for k in range(n1):
            last=k==n1-1
            if last: lu,pv,_=s.getrf(A); w=m; rhs=Ek
            else: lu,pv,_=s.getrf(np.r_[A,bl(k+1,k)]); U2=bl(k+1,k+2) if k+2<n1 else Z[:,:0]; rhs=np.block([[B,np.zeros((m,U2.shape[1]),dt),Ek],[dg(k+1),U2,E(k+1)]])
            pm=np.arange(lu.shape[0])
            for i,j in enumerate(pv):
                if i!=j: pm[[i,j]]=pm[[j,i]]
            X=rhs[pm]; Y=s.trs(1.,lu[:m],X[:m],lower=1,diag=1); L2=lu[m:]
            Fl=s.trs(1.,lu[:m],F0,side=1,lower=0)                       # border row multiplier F0 U^-1
            if last: s.st.append((lu,pm,Y,Fl)); T-=Fl@Y; break
            X2=X[m:]-L2@Y; nu=U2.shape[1]; s.st.append((lu,pm,Y,Fl)); G=Fl@Y; A=X2[:,:m]; B=X2[:,m:m+nu]; Ek=X2[:,m+nu:]
            T-=G[:,m+nu:]; F0=F1-G[:,:m]; F1=(F(k+2)-G[:,m:m+nu]) if nu else None
        s.T=sl.lu_factor(T,check_finite=False)
    def mul(s,x):
        h=x[:-1].reshape(s.nt,s.nx); y=s.DtH@h-np.einsum('tij,tj->ti',s.J,h)+s.z*h; return np.r_[y.ravel()+s.c*x[-1],s.r@x[:-1]]
    def raw(s,v):
        m,N,n1=s.m,s.N,s.N-1; dt=np.result_type(v,s.dt); f=v[:-1].reshape(N,m).astype(dt); t=np.r_[f[n1],v[-1]].astype(dt); cur=f[0]; ys=[]
        tri=lambda lu,y,lo:sl.solve_triangular(lu[:m],y,lower=lo,unit_diagonal=lo,check_finite=False)
        for k in range(n1):
            lu,pm,Y,Fl=s.st[k]; q=(cur if k==n1-1 else np.r_[cur,f[k+1]])[pm]; y=tri(lu,q[:m],True); ys.append(y); t=t-Fl@y
            if k<n1-1: cur=q[m:]-lu[m:]@y
        e=sl.lu_solve(s.T,t,check_finite=False); x=[None]*(N+1); x[n1]=e[:m]
        for k in range(n1-1,-1,-1):
            lu,pm,Y,Fl=s.st[k]; w=(Y.shape[1]-s.b)//m; y=ys[k]-Y[:,w*m:]@e
            for a in range(w): y=y-Y[:,a*m:(a+1)*m]@x[k+1+a]
            x[k]=tri(lu,y,False)
        return np.r_[np.concatenate(x[:N]),e[m]]
    def solve(s,b,it=4,tol=1e-12):
        x=s.raw(b); n0=np.linalg.norm(b)+1e-300
        for j in range(it):
            r=b-s.mul(x); s.err=np.linalg.norm(r)/n0; s.nit=j
            if s.err<tol: break
            x=x+s.raw(r)
        return x
