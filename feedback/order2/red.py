"""Reduced response system (I,b) of ORDER2.md Section 3, on the background of data h. Heun in the cone label, trapezoid on a cone, exact quadratic start at the center.
Returns K(y,y), I(y,y)=D_h(f) at arrival, and the parts of I(V,V): source, I-term, b-term."""
import numpy as np,numba as nb
O=dict(cache=True,error_model='numpy')
@nb.njit(**O)
def rhs(v,h,K,I,b,x,ext,i,N,dh,dK,dI,db,dx,part):
    """x: data of the added field (used if ext is empty); ext: prescribed source density e(v)"""
    C=np.exp(-K[i]);lp=C;r=0.;ph=0.;L=0.;Gi=0.;Q=0.;q0=0.;T0=0.;px=0.;g0=1.
    n=N-i;R=np.zeros(n);l=np.zeros(n);th=np.zeros(n);p=np.zeros(n);nu=np.zeros(n);Z=np.zeros(n);tx=np.zeros(n);Nn=np.ones(n);g=np.ones(n)
    l[0]=C;p[0]=h[i];nu[0]=C;px0=x[i]
    for k in range(1,n):
        j=i+k;d=v[j]-v[j-1];l[k]=np.exp(-K[j]);dr=d*(l[k]+l[k-1])/2;R[k]=R[k-1]+dr;ph+=dr*(h[j]+h[j-1])/2;px+=dr*(x[j]+x[j-1])/2;p[k]=ph/R[k];th[k]=h[j]-p[k];tx[k]=x[j]-px/R[k]
        q=th[k]**2/R[k];L+=dr*(q+q0)/2;q0=q;g[k]=np.exp(L);Gi+=dr*(g[k]+g[k-1])/2;T=th[k]**2*g[k];Q+=dr*(T/3 if k==1 else (T+T0)/2);T0=T
        kd=C*Q/R[k]**2;dK[j]=kd;dh[j]=kd*th[k];dx[j]=kd*tx[k];nu[k]=C*Gi/R[k];Nn[k]=Gi/R[k]/g[k]
        Z[k]=Z[k-1]+(nu[k]+nu[k-1])/2*(p[k]-p[k-1])
    dK[i]=0.;dh[i]=0.;dx[i]=0.;dI[i]=0.;db[i]=0.;part[:,i]=0.
    s1=0.;s2=0.;s3=0.;s4=0.;s5=0.;f1=f2=f3=f4=f6=0.;f5=2*C*b[i];B=0.
    for k in range(1,n):
        j=i+k;w=(v[j]-v[j-1])/2
        e=ext[j] if len(ext) else tx[k]**2
        a1=nu[k]*l[k]*e;a2=l[k]*I[j]*(nu[k]*th[k]**2-Z[k]**2/nu[k]);a3=l[k]*I[j]*2*Z[k]/nu[k];a4=2*l[k]*b[j]*(nu[k]*th[k]+Z[k]);a5=2*l[k]*b[j];a6=l[k]*I[j]*Z[k]/nu[k]
        c=2*w/3 if k==1 else w                      # integrands ~ r^2 in the first cell (a1,a2)
        s1+=c*(a1+f1);s2+=c*(a2+f2);s3+=w*(a3+f3);s4+=w*(a4+f4);s5+=w*(a5+f5);B+=w*(a6+f6);f1,f2,f3,f4,f5,f6=a1,a2,a3,a4,a5,a6
        q=1/(Nn[k]*R[k]**2);part[0,j]=q*s1;part[1,j]=q*(s2+Z[k]*s3);part[2,j]=q*(s4-Z[k]*s5);dI[j]=part[0,j]+part[1,j]+part[2,j]
        if k==1: db[i]=I[i]*Z[1]/R[1]
        db[j]=I[j]*Z[k]/R[k]+dK[j]*(b[j]-s5/2/R[k])+dK[j]/R[k]*B
    return
@nb.njit(**O)
def run(v,h0,x0,es,store):
    """es: (N,N) source array or shape (0,0)"""
    N=len(v);h=h0.copy();x=x0.copy();K=np.zeros(N);I=np.zeros(N);b=np.zeros(N);P=np.zeros((3,N));M=N if store else 1
    KK=np.zeros((M,N));II=np.zeros((M,N));Ka=np.zeros(N);Ia=np.zeros(N);Pa=np.zeros((3,N));z=np.zeros(0)
    d1=np.zeros((5,N));d2=np.zeros((5,N));p1=np.zeros((3,N));p2=np.zeros((3,N))
    for i in range(N-1):
        d=v[i+1]-v[i]
        rhs(v,h,K,I,b,x,es[i] if len(es) else z,i,N,d1[0],d1[1],d1[2],d1[3],d1[4],p1)
        rhs(v,h+d*d1[0],K+d*d1[1],I+d*d1[2],b+d*d1[3],x+d*d1[4],es[i+1] if len(es) else z,i+1,N,d2[0],d2[1],d2[2],d2[3],d2[4],p2)
        for j in range(i+1,N):
            h[j]+=d*(d1[0,j]+d2[0,j])/2;K[j]+=d*(d1[1,j]+d2[1,j])/2;I[j]+=d*(d1[2,j]+d2[2,j])/2;b[j]+=d*(d1[3,j]+d2[3,j])/2;x[j]+=d*(d1[4,j]+d2[4,j])/2
            for m in range(3): P[m,j]+=d*(p1[m,j]+p2[m,j])/2
        if not np.isfinite(K[N-1]): return Ka,Ia,Pa,KK,II
        Ka[i+1]=K[i+1];Ia[i+1]=I[i+1];Pa[:,i+1]=P[:,i+1]
        if store: KK[i+1]=K;II[i+1]=I
    return Ka,Ia,Pa,KK,II
E0=np.zeros((0,0))
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
FAM={'one':lambda v:v*G(v,1.2,.35),'two':lambda v:G(v,1.,.3)-.7*G(v,2.,.25),'packet':lambda v:np.sin(6*v)*G(v,1.5,.6),'core':lambda v:G(v,.4,.15)+.15*G(v,2.3,.4),'ker':lambda v:1.5*G(v,.1,.05)+(1-2*v)*np.exp(-(v/2.2)**8),'lin':lambda v:v,'sq':lambda v:v*v,'steps':lambda v:np.tanh(10*(v-1))*G(v,1.2,.5)}
