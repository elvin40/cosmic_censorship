"""Closed characteristic family. label (y,v), lam=exp(-K)=r_v, nu=-r_y, p=phi_r on the cone, q=phi_v=lam*p.
 log g=int r^(2e-n) p^2 dr, c=C g, C=exp(-K(y,y)),  K_y = f*(c-<c>)/r, c-<c>=r^-n int r^(2e) c p^2 dr, nu=C+int K_y lam dv
 q_y=(e/r)(nu q-lam phi_y), phi_y=e r^-e int nu r^(e-1) p dr.
 parameters: e reflection coefficient, n exponent of gravity, f factor.
 4D scalar field: e=1,n=1,f=1.  D dimensions: n=f=D-3, e=(D-2)/2.  reflection family: n=f=1, e free.  coupling family: e=n=1, f free."""
import numpy as np,numba as nb
J=dict(cache=True,error_model='numpy')
@nb.njit(**J)
def pint(a,F,r,i,n,o):
    """o=int_0^r r^a F dr, F linear in r on each cell"""
    o[i]=0;ra=0j;rb=0j
    for j in range(i+1,n):
        x=r[j];y=r[j-1];d=x-y;pa=np.exp((a+1)*np.log(x));pb=pa*x
        A=(pa-ra)/(a+1);B=(pb-rb)/(a+2);ra=pa;rb=pb
        o[j]=o[j-1]+(F[j-1]*(x*A-B)+F[j]*(B-y*A))/d
@nb.njit(**J)
def cone(v,K,q,i,n,e,ng,f,r,nu,Gk,Gq,e1,e2):
    """Gk=K_y r^-e1, Gq=q_y r^-e2"""
    N=n;lam=np.exp(-K);p=q/lam;C=lam[i];r[i]=0
    for j in range(i+1,n): r[j]=r[j-1]+.5*(lam[j]+lam[j-1])*(v[j]-v[j-1])
    a=np.empty(N,np.complex128);b=np.empty(N,np.complex128);w=np.empty(N,np.complex128)
    p2=p*p
    pint(2*e-ng,p2,r,i,n,a);c=C*np.exp(a)
    pint(2*e,c*p2,r,i,n,b)
    Gk[i]=f*C*p2[i]/(2*e+1)
    for j in range(i+1,n): Gk[j]=f*b[j]*np.exp(-(ng+1+e1)*np.log(r[j]))
    pint(e1,Gk,r,i,n,a)
    for j in range(i,n): nu[j]=C+a[j]
    pint(e-1,nu*p,r,i,n,b)
    for j in range(i+1,n):
        fy=e*np.exp(-e*np.log(r[j]))*b[j]
        Gq[j]=e*(nu[j]*q[j]-lam[j]*fy)*np.exp(-(1+e2)*np.log(r[j]))
    L=n-i
    Gq[i]=(3*Gq[i+1]-3*Gq[i+2]+Gq[i+3]) if L>3 else (2*Gq[i+1]-Gq[i+2] if L>2 else (Gq[i+1] if L>1 else 0j))
@nb.njit(**J)
def wt(a,x,y,h):
    """int over a step of r^a, r linear from x to y (y may be 0)"""
    d=x-y
    if abs(x)==0 or (abs(y)>0 and y.real<=0): return complex(np.nan)
    if abs(d)<1e-3*abs(x): return h*np.exp(a*np.log(.5*(x+y)))
    A=np.exp((a+1)*np.log(x));B=0j if abs(y)==0 else np.exp((a+1)*np.log(y))
    return h*(A-B)/((a+1)*d)
@nb.njit(**J)
def run(v,p0,e,ng,f,store):
    N=len(v);K=np.zeros(N,np.complex128);q=p0.astype(np.complex128);KK=np.zeros((N if store else 1,N),np.complex128);E=np.zeros(N,np.complex128)
    e1=2*e-ng;e2=min(e1,0.);r=np.zeros(N,np.complex128);nu=r.copy();G=r.copy();H=r.copy();r2=r.copy();nu2=r.copy();G2=r.copy();H2=r.copy()
    cone(v,K,q,0,N,e,ng,f,r,nu,G,H,e1,e2)
    for i in range(N-1):
        h=v[i+1]-v[i];K1=K.copy();q1=q.copy()
        for it in range(3):
            for j in range(i+1,N):
                y=(r2[j] if it else r[j]-h*nu[j])
                if j==i+1: y=0j
                if it==0: g=G[j];s=H[j]
                else: g=.5*(G[j]+G2[j]);s=.5*(H[j]+H2[j])
                if j==i+1 and it==0: y=0j
                K1[j]=K[j]+g*wt(e1,r[j],y,h);q1[j]=q[j]+s*wt(e2,r[j],y,h)
            for j in range(i+1,N):
                if not (abs(K1[j].real)<=25 and abs(q1[j].real)<1e12): return E,KK,i
            cone(v,K1,q1,i+1,N,e,ng,f,r2,nu2,G2,H2,e1,e2)
        K=K1;q=q1;r[:]=r2;nu[:]=nu2;G[:]=G2;H[:]=H2;E[i+1]=K[i+1]
        if store: KK[i+1,i+1:]=K[i+1:]
    return E,KK,N-1
def sol(v,p,s,e=1.,n=1.,f=1.,store=False):
    """K and kappa=s dK/ds"""
    E,KK,last=run(v,p*s*(1+1e-20j),float(e),float(n),float(f),store);X=KK if store else E
    return X.real,X.imag*1e20,last>=len(v)-1
def marg(K,k):
    """M=(kappa/(e^K-1)-2)/(2(1-e^-K)); M>=0 iff kappa>=2(e^K-1); weak limit W4/W2^2"""
    with np.errstate(all='ignore'): return (k/np.expm1(K)-2)/(-2*np.expm1(-K))
def thr(v,p,**q):
    lo,hi=0,1.
    while sol(v,p,hi,**q)[2]: lo=hi;hi*=2;
    if hi>1e6: return np.inf
    while hi-lo>1e-5*hi:
        m=(lo+hi)/2
        if sol(v,p,m,**q)[2]: lo=m
        else: hi=m
    return lo
if __name__=='__main__':
    import sys;sys.path.insert(0,'../refcode');import ref
    for N in(101,201,401):
        v=np.linspace(0,1,N);o=[]
        for p in(.5+0*v,2*v/3,1.5*(v-.4)*np.exp(-20*(v-.4)**2)):
            K,k,ok=sol(v,p,.1);o.append(marg(K,k)[-1])
        s=1.5;K,k,ok=sol(v,p,s)
        r=np.linspace(0,1,801);P=1.5*(r-.4)*np.exp(-20*(r-.4)**2)*s;phi=-1.5/40*np.exp(-20*(r-.4)**2)*s
        print(N,o,ok,K[-1],k[-1],ref.one(r,np.full(801,1/800),phi+r*P)[1][-1])
