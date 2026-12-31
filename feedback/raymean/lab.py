"""All labels (y,v): K, kap/2, T(y,v)=v^-1 int_{r(y,v)}^v lam psi(a) dr for lines s*h through zero.
Outputs: arrival arrays (K,kap/2,T,P0 surplus); smallest gap measures over all labels.
J = min over labels with K>1e-6 of gap/(K(K+T)); Jc = min of (kap/2-(e^K-1)-T)/(K(e^K-1))."""
import numpy as np,numba as nb
from core import rhs,O
@nb.njit(**O)
def run(v,h0,muth=.9999,skip=8):
    N=len(v);h=h0.copy();hd=h0.copy();K=np.zeros(N);Kd=np.zeros(N);T=np.zeros(N);A=np.zeros((5,N));B=np.zeros((5,N));o=np.zeros(1);R=np.zeros((3,N));pk=0.
    Lb=np.zeros(N);L0=np.zeros(N);p=0.;q0=0.;s=0.
    for j in range(1,N):
        d=v[j]-v[j-1];p+=d*(h[j]+h[j-1])/2;q=(h[j]-p/v[j])**2/v[j];L0[j]=L0[j-1]+d*(q+q0)/2;q0=q;s+=d*(L0[j]+L0[j-1])/2;Lb[j]=s/v[j]
    J=np.array([1e300,0,0,1e300,0,0,1e300,0,0])                     # J,y,v ; Jc,y,v ; min gap/(kap/2+K+T),y,v
    for i in range(N-1):
        rhs(v,h,K,hd,Kd,i,N,A,o);pk=max(pk,o[0]);d=v[i+1]-v[i]
        if not np.isfinite(o[0]) or o[0]>muth: return i,R,pk,J,L0
        rhs(v,h+d*A[1],K+d*A[0],hd+d*A[3],Kd+d*A[2],i+1,N,B,o)
        for j in range(i+1,N):
            K[j]+=d*(A[0,j]+B[0,j])/2;h[j]+=d*(A[1,j]+B[1,j])/2;Kd[j]+=d*(A[2,j]+B[2,j])/2;hd[j]+=d*(A[3,j]+B[3,j])/2;T[j]+=d*(A[4,j]+B[4,j])/2
            if j>=i+skip and K[j]>1e-6 and i>=skip:
                k=Kd[j]/2;t=T[j]/v[j];g=k-K[j]-t;a=g/(K[j]*(K[j]+t));b=(k-np.expm1(K[j])-t)/(K[j]*np.expm1(K[j]));c=g/(k+K[j]+t)
                if a<J[0]: J[0]=a;J[1]=v[i+1];J[2]=v[j]
                if b<J[3]: J[3]=b;J[4]=v[i+1];J[5]=v[j]
                if c<J[6]: J[6]=c;J[7]=v[i+1];J[8]=v[j]
        if not K[i+1]<14.: return i,R,pk,J,L0
        R[0,i+1]=K[i+1];R[1,i+1]=Kd[i+1]/2;R[2,i+1]=T[i+1]/v[i+1]
    return N,R,pk,J,L0
def thr(v,f,it=45,s0=None):
    ok=lambda s:run(v,s*f)[0]==len(v)
    a=1/np.ptp(f)
    while not ok(a): a/=1.4
    b=a*1.2
    while ok(b): a=b;b*=1.2
    for _ in range(it):
        c=(a+b)/2;a,b=(c,b) if ok(c) else (a,c)
    return a
def grid(N,eps,cs=(),dl=None,R=1.,f=.45):
    """rays spread over the scales eps..R, over windows around c with width w, and geometrically toward the last ray down to dl"""
    m=len(cs)+(dl is not None);g=f/max(m,1);F0=lambda v:np.arcsinh(v/eps)/np.arcsinh(R/eps);P=[lambda v,c=c,w=w:(np.arcsinh((v-c)/w)+np.arcsinh(c/w))/(np.arcsinh((R-c)/w)+np.arcsinh(c/w)) for c,w in cs]
    F=lambda v:(1-g*len(P))*F0(v)+g*sum(p(v) for p in P)
    # invert by dense table in log and linear scale
    t=np.unique(np.r_[0,np.geomspace(eps*1e-3,R,200001),np.linspace(0,R,200001)[1:]])
    if dl is None: v=np.interp(np.linspace(0,1,N),F(t),t)
    else:
        n=int(g*N);tail=R-R*.3*np.exp(-np.linspace(0,np.log(.3/dl),n));x=F(t);b=np.interp(R*.7,t,x);v=np.r_[np.interp(np.linspace(0,b,N-n),x,t),tail[1:],R]
    v[0]=0;v[-1]=R;return np.unique(v)
