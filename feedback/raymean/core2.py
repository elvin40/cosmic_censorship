"""core.py with one more output per ray: Q = int (nu/r)(1+a)(Ao(rV)-<Ao>_tilt) dy = 1/2 int Da(h)[h] ds; eta part = kap/2-Q, entropy part = Q-K-T. K, kappa=s dK/ds (tangent linear), T = V^-1 int_0^V lam psi(a) dr on every ray V, psi(a)=(1+a)log(1+a)-a, and Hout-integral pieces.
(G) <=> kappa/2 >= K+T. Heun in the cone label, trapezoid on cones. Labels = initial radii."""
import numpy as np,numba as nb
O=dict(cache=True,error_model='numpy')
@nb.njit(**O)
def rhs(v,h,K,hd,Kd,i,N,F,o):
    # F rows: 0 K_y,1 h_y,2 Kd_y,3 hd_y,4 lam*psi*nu
    C=np.exp(-K[i]);Cd=-Kd[i]*C;lp=C;lpd=Cd;r=0.;rd=0.;p=0.;pd=0.;L=0.;Ld=0.;J=0.;Jd=0.;Q=0.;Qd=0.;q0=0.;q0d=0.;g0=1.;g0d=0.;t0=0.;t0d=0.;mm=0.;Lg=0.;b0=0.
    F[:,i]=0.
    for j in range(i+1,N):
        d=(v[j]-v[j-1])/2;l=np.exp(-K[j]);ld=-Kd[j]*l;dr=d*(l+lp);drd=d*(ld+lpd);r+=dr;rd+=drd
        p+=dr*(h[j]+h[j-1])/2;pd+=(drd*(h[j]+h[j-1])+dr*(hd[j]+hd[j-1]))/2
        t=h[j]-p/r;td=hd[j]-pd/r+p*rd/r**2
        q=t*t/r;qd=2*t*td/r-q*rd/r
        L+=dr*(q+q0)/2;Ld+=(drd*(q+q0)+dr*(qd+q0d))/2
        g=np.exp(L);gd=g*Ld;J+=dr*(g+g0)/2;Jd+=(drd*(g+g0)+dr*(gd+g0d))/2
        w=t*t*g;wd=2*t*td*g+t*t*gd
        c=1/3 if j==i+1 else .5
        Q+=c*dr*(w+t0);Qd+=c*(drd*(w+t0)+dr*(wd+t0d))
        k=C*Q/r**2;kd=(Cd*Q+C*Qd)/r**2-2*k*rd/r;nu=C*J/r;a=k*r/nu
        F[0,j]=k;F[1,j]=k*t;F[2,j]=kd;F[3,j]=kd*t+k*td;F[4,j]=l*nu*((1+a)*np.log1p(a)-a)
        b1=L*g;Lg+=dr*(b1+b0)/2;b0=b1;F[5,j]=nu/r*(1+a)*(np.log1p(a)-(Lg/J-np.log(J/r)))   # linear parts cancel exactly on the grid
        m=1-J/r/g
        if not m<=mm: mm=m
        lp=l;lpd=ld;q0=q;q0d=qd;g0=g;g0d=gd;t0=w;t0d=wd
    o[0]=mm
@nb.njit(**O)
def run(v,h0,muth=.995):
    """returns last ray index arrived+1, K, kappa, T per ray"""
    N=len(v);h=h0.copy();hd=h0.copy();K=np.zeros(N);Kd=np.zeros(N);T=np.zeros(N);A=np.zeros((6,N));B=np.zeros((6,N));o=np.zeros(1);R=np.zeros((4,N));Q=np.zeros(N);pk=0.
    for i in range(N-1):
        rhs(v,h,K,hd,Kd,i,N,A,o);pk=max(pk,o[0]);d=v[i+1]-v[i]
        if not np.isfinite(o[0]) or o[0]>muth: return i,R,pk
        rhs(v,h+d*A[1],K+d*A[0],hd+d*A[3],Kd+d*A[2],i+1,N,B,o)
        if not np.isfinite(o[0]): return i,R,pk
        for j in range(i+1,N):
            K[j]+=d*(A[0,j]+B[0,j])/2;h[j]+=d*(A[1,j]+B[1,j])/2;Kd[j]+=d*(A[2,j]+B[2,j])/2;hd[j]+=d*(A[3,j]+B[3,j])/2;T[j]+=d*(A[4,j]+B[4,j])/2;Q[j]+=d*(A[5,j]+B[5,j])/2
        if not K[i+1]<12.: return i,R,pk                          # singular on this grid: not a regular solution
        R[0,i+1]=K[i+1];R[1,i+1]=Kd[i+1];R[2,i+1]=T[i+1]/v[i+1];R[3,i+1]=Q[i+1]
    return N,R,pk
def thr(v,f,it=45):
    ok=lambda s:run(v,s*f)[0]==len(v)
    a=1/np.ptp(f)
    while not ok(a): a/=1.5
    b=a*1.3
    while ok(b): a=b;b*=1.3
    for _ in range(it):
        c=(a+b)/2
        if ok(c): a=c
        else: b=c
    return a
def margin(R): K,k,T=R[:3];return (k/2-K-T)/np.where(K>0,K*(K+T),1)     # (G) <=> >=0; weak-field limit <A4>/K2^2
