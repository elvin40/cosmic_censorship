"""Curved target dn^2+f(n)^2dx^2, curvature kc (Ric=2G). Base = arbitrary data along the geodesic n=0. Second-order response of K to normal data n (x data kept fixed): Jacobi field + second-order change of x.
Exact test: n=c(x), c''=-kc c, is an isometry composed with a reparametrization: D[c]=DK[delta], delta_phi=int (c'^2-kc c^2)/2 dphi."""
from mf import *
@nb.njit(**O)
def zz(p,g,r,C,i,N,Z,nu):
    J=0.;Z[i]=0.;nu[i]=C
    for j in range(i+1,N): J+=(r[j]-r[j-1])*(g[j]+g[j-1])/2;nu[j]=C*J/r[j];Z[j]=Z[j-1]+(nu[j]+nu[j-1])/2*(p[j]-p[j-1])
@nb.njit(**O)
def stage(v,h,X,A,K,k,kc,i,N,r,ph,t,g,kd,sx,xx,q,f):
    """rates for n fields X (m,N), and per pair (a=A[c],k[c])"""
    n=X.shape[0];C=np.exp(-K[i]);Zx=np.zeros(N);nu=np.zeros(N);zz(ph[0],g,r,C,i,N,Zx,nu);P=np.zeros((n,N));Z=np.zeros((n,N));e=np.zeros(N);s=np.zeros(N)
    for p in range(n):
        lin(v,X[p],K,i,N,r,kd,sx[p],xx[p])
        for j in range(i,N): P[p,j]=X[p,j]-sx[p,j]
        zz(P[p],g,r,C,i,N,Z[p],nu)
        S=0.;s0=0.                                         # (r n_y)_v = nu n_v - kc r n x_y x_v
        for j in range(i+1,N): s1=-kc*P[p,j]*t[0,j]*Zx[j]/r[j];xx[p,j]+=s1;S+=(r[j]-r[j-1])*(s1+s0)/2;Z[p,j]+=S;s0=s1
    c=0
    for p in range(n):
        for o in range(p,n):
            s[i]=0.
            for j in range(i+1,N):
                e[j]=sx[p,j]*sx[o,j]-kc*P[p,j]*P[o,j]*t[0,j]**2
                s[j]=kc/2*(P[p,j]*(Z[o,j]*t[0,j]+sx[o,j]*Zx[j])+P[o,j]*(Z[p,j]*t[0,j]+sx[p,j]*Zx[j]))/r[j]
            per(v,h,A[c],K,k[c],i,N,r,ph,t,g,kd,e,q[c],f[c])
            for j in range(i+1,N): f[c,0,j]+=s[j]
            c+=1
@nb.njit(**O)
def respk(v,h0,X0,kc,li,lj,muth=.9999):
    N=len(v);n=X0.shape[0];m=n*(n+1)//2;M=len(li);h=h0.copy();K=np.zeros(N);X=X0.copy();A=np.zeros((m,1,N));k=np.zeros((m,N));KK=np.zeros(M);kk=np.zeros((m,M))
    w=[np.zeros(N) for _ in range(6)];p1=np.zeros((1,N));t1=np.zeros((1,N));p2=np.zeros((1,N));t2=np.zeros((1,N));s1=np.zeros((n,N));x1=np.zeros((n,N));s2=np.zeros((n,N));x2=np.zeros((n,N));q1=np.zeros((m,N));q2=np.zeros((m,N));f1=np.zeros((m,1,N));f2=np.zeros((m,1,N))
    for i in range(N-1):
        d=v[i+1]-v[i]
        if not geo(v,h,K,i,N,w[0],p1,t1,w[1],w[2])<muth: return i+1,KK,kk
        stage(v,h,X,A,K,k,kc,i,N,w[0],p1,t1,w[1],w[2],s1,x1,q1,f1)
        ha=h.copy();Ka=K.copy();Xa=X.copy();Aa=A.copy();ka=k.copy()
        for j in range(i+1,N):
            ha[0,j]+=d*w[2][j]*t1[0,j];Ka[j]+=d*w[2][j]
            for p in range(n): Xa[p,j]+=d*x1[p,j]
            for c in range(m): Aa[c,0,j]+=d*f1[c,0,j];ka[c,j]+=d*q1[c,j]
        if not geo(v,ha,Ka,i+1,N,w[3],p2,t2,w[4],w[5])<muth: return i+1,KK,kk
        stage(v,ha,Xa,Aa,Ka,ka,kc,i+1,N,w[3],p2,t2,w[4],w[5],s2,x2,q2,f2)
        for j in range(i+1,N):
            h[0,j]+=d*(w[2][j]*t1[0,j]+w[5][j]*t2[0,j])/2;K[j]+=d*(w[2][j]+w[5][j])/2
            for p in range(n): X[p,j]+=d*(x1[p,j]+x2[p,j])/2
            for c in range(m): A[c,0,j]+=d*(f1[c,0,j]+f2[c,0,j])/2;k[c,j]+=d*(q1[c,j]+q2[c,j])/2
        for q in range(M):
            if li[q]==i+1:
                KK[q]=K[lj[q]]
                for c in range(m): kk[c,q]=k[c,lj[q]]
    return 0,KK,kk
def hof(v,phi): return np.gradient(v*phi,v,edge_order=2)      # h from phi on the first cone
if __name__=='__main__':
    for N in (201,401,801):
        v=np.linspace(0,2.5,N);G=(N-1)//20;li=np.array([8,14,20,20])*G;lj=np.array([14,20,20,20])*G
        ph=lambda v:np.exp(-((v-1.3)/.4)**2)-.6*np.exp(-((v-.5)/.3)**2);h=hof(v,ph(v));t=thr(v,h[None]);f=.8*t*ph(v);h=.8*t*h;Kf=lambda h:resp(v,h[None],0*h[None],li,lj)[1]
        for kc in (0.,-4.,3.):
            a=abs(kc)**.5;c=np.cosh(a*(f-.2)) if kc<0 else np.cos(a*(f-.2));w=((a*np.sinh(a*(f-.2)))**2+a*a*c*c)/2 if kc<0 else (((a*np.sin(a*(f-.2)))**2-kc*c*c)/2)
            fv=np.gradient(f,v,edge_order=2);dl=np.r_[0,np.cumsum((w*fv)[1:]*np.diff(v)/2+(w*fv)[:-1]*np.diff(v)/2)];e=1e-4;dK=(Kf(h+e*hof(v,dl))-Kf(h-e*hof(v,dl)))/2/e
            q=respk(v,h[None],hof(v,c)[None],kc,li,lj)
            x=np.cos(3*v);o=respk(v,h[None],x[None],0.,li,lj)[2]-resp(v,h[None],x[None],li,lj)[2]
            print(N,kc,'D[c]',np.round(q[2][0],5),'DK[delta]',np.round(dK,5),'k=0 consistency',np.abs(o).max())
