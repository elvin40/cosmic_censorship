"""Referee's fourth-order code. Labels (y,v), v=v(x) with uniform x (smooth map), RK4 over two cells per step (stages at i,i+1,i+1,i+2), four-point cumulative quadrature on each cone.
Everything is a truncated Taylor series in one parameter t: arrays (M,N), M = order+1. run(v,vp,H) -> KK[a,m,j]: K at cone 2a, SS: S=v-y-r at cone 2a (or h if hs), Kc[m,j]: K at arrival, code.
Differs from dn.py/jet.py in quadrature order, time integrator, step, and grid map. No code shared."""
import numpy as np,numba as nb
J=dict(cache=True,error_model='numpy',fastmath=False)
@nb.njit(**J)
def mul(a,b,c,i,N):
    M=a.shape[0]
    for n in range(M-1,-1,-1):
        for j in range(i,N):
            s=0.
            for k in range(n+1): s+=a[k,j]*b[n-k,j]
            c[n,j]=s
@nb.njit(**J)
def expn(a,c,i,N,sg):
    M=a.shape[0]
    for j in range(i,N):
        c[0,j]=np.exp(sg*a[0,j])
        for n in range(1,M):
            s=0.
            for k in range(1,n+1): s+=k*sg*a[k,j]*c[n-k,j]
            c[n,j]=s/n
@nb.njit(**J)
def inv(a,c,i,N):
    M=a.shape[0]
    for j in range(i,N):
        z=1/a[0,j];c[0,j]=z
        for n in range(1,M):
            s=0.
            for k in range(1,n+1): s+=a[k,j]*c[n-k,j]
            c[n,j]=-s*z
@nb.njit(**J)
def cum(f,c,i,N,dx):
    M=f.shape[0];n=N-i
    for m in range(M):
        c[m,i]=0.
        for j in range(i,N-1):
            if n>=4:
                if j==i: w=(9*f[m,j]+19*f[m,j+1]-5*f[m,j+2]+f[m,j+3])/24
                elif j==N-2: w=(9*f[m,j+1]+19*f[m,j]-5*f[m,j-1]+f[m,j-2])/24
                else: w=(-f[m,j-1]+13*f[m,j]+13*f[m,j+1]-f[m,j+2])/24
            elif n==3:
                w=(5*f[m,j]+8*f[m,j+1]-f[m,j+2])/12 if j==i else (5*f[m,j+1]+8*f[m,j]-f[m,j-1])/12
            else: w=(f[m,j]+f[m,j+1])/2
            c[m,j+1]=c[m,j]+w*dx
@nb.njit(**J)
def rhs(vp,h,K,i,N,dx,sh,k,F,lam,r,ri,th,g,T1,T2,T3):
    """k=dK/dx, F=dh/dx at cone i"""
    M=h.shape[0];expn(K,lam,i,N,-1.)
    ec=lam[:,i].copy()*vp[i]
    for m in range(M):
        for j in range(i,N): lam[m,j]*=vp[j]
    cum(lam,r,i,N,dx);inv(r,ri,i+1,N);mul(h,lam,T1,i,N);cum(T1,T2,i,N,dx);mul(T2,ri,T1,i+1,N)
    for m in range(M):
        th[m,i]=0
        for j in range(i+1,N): th[m,j]=h[m,j]-T1[m,j]
    mul(th,th,T1,i,N)
    if sh:
        for j in range(i,N):
            for m in range(M-1,0,-1): T1[m,j]=T1[m-1,j]
            T1[0,j]=0
    mul(T1,lam,T2,i,N);mul(T2,ri,T3,i+1,N)
    for m in range(M): T3[m,i]=0
    cum(T3,T1,i,N,dx);expn(T1,g,i,N,1.);mul(T2,g,T3,i,N);cum(T3,T1,i,N,dx);mul(ri,ri,T2,i+1,N);mul(T1,T2,T3,i+1,N)
    for j in range(i+1,N):
        for n in range(M):
            s=0.
            for q in range(n+1): s+=ec[q]*T3[n-q,j]
            k[n,j]=s
    mul(k,th,F,i+1,N)
    for m in range(M): k[m,i]=0;F[m,i]=0
@nb.njit(**J)
def run(v,vp,H,sh=False,store=True,hs=False):
    M,N=H.shape;dx=1.;h=H.copy();K=np.zeros((M,N));Kc=np.zeros((M,N));C=(N-1)//2+1
    KK=np.zeros((C if store else 1,M,N));SS=np.zeros((C if store else 1,M,N))
    k1=np.zeros((M,N));f1=np.zeros((M,N));k2=np.zeros((M,N));f2=np.zeros((M,N));k3=np.zeros((M,N));f3=np.zeros((M,N));k4=np.zeros((M,N));f4=np.zeros((M,N));hp=np.zeros((M,N));Kp=np.zeros((M,N))
    W=np.zeros((9,M,N));e=np.zeros((M,N));s=np.zeros((M,N))
    lam,r,ri,th,g,a,b,c=W[0],W[1],W[2],W[3],W[4],W[5],W[6],W[7]
    for i in range(0,N,2):
        if store:
            expn(K,e,i,N,-1.)
            for m in range(M):
                for j in range(i,N): e[m,j]=-e[m,j]*vp[j]
            for j in range(i,N): e[0,j]=-np.expm1(-K[0,j])*vp[j]
            cum(e,s,i,N,dx);KK[i//2,:,i:]=K[:,i:];SS[i//2,:,i:]=h[:,i:] if hs else s[:,i:]
        Kc[:,i]=K[:,i]
        if i>=N-1: break
        rhs(vp,h,K,i,N,dx,sh,k1,f1,lam,r,ri,th,g,a,b,c)
        if not np.isfinite(k1[0,N-1]+k1[0,i+1]): return KK,SS,Kc,i
        for m in range(M):
            for j in range(i+1,N): hp[m,j]=h[m,j]+dx*f1[m,j];Kp[m,j]=K[m,j]+dx*k1[m,j]
        rhs(vp,hp,Kp,i+1,N,dx,sh,k2,f2,lam,r,ri,th,g,a,b,c)
        for m in range(M): Kc[m,i+1]=K[m,i+1]+dx*(k1[m,i+1])/2
        if i+2>N-1: break
        for m in range(M):
            for j in range(i+1,N): hp[m,j]=h[m,j]+dx*f2[m,j];Kp[m,j]=K[m,j]+dx*k2[m,j]
        rhs(vp,hp,Kp,i+1,N,dx,sh,k3,f3,lam,r,ri,th,g,a,b,c)
        for m in range(M):
            for j in range(i+2,N): hp[m,j]=h[m,j]+2*dx*f3[m,j];Kp[m,j]=K[m,j]+2*dx*k3[m,j]
        rhs(vp,hp,Kp,i+2,N,dx,sh,k4,f4,lam,r,ri,th,g,a,b,c)
        if not np.isfinite(k4[0,i+2:].sum()): return KK,SS,Kc,i
        for m in range(M):
            for j in range(i+2,N):
                h[m,j]+=dx*(f1[m,j]+2*f2[m,j]+2*f3[m,j]+f4[m,j])/3;K[m,j]+=dx*(k1[m,j]+2*k2[m,j]+2*k3[m,j]+k4[m,j])/3
    return KK,SS,Kc,-1
def lin(R,N): return np.linspace(0,R,N),np.full(N,R/(N-1))
def sinhgrid(R,N,c,eps,f=.6):
    """a fraction f of the points clustered at c with core eps: x(v)=(1-f)v/R+f*(asinh((v-c)/eps)+..)/..; returns v,dv/dx"""
    a=np.arcsinh(-c/eps);b=np.arcsinh((R-c)/eps);x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.full(N,float(R));F=lambda t:(1-f)*t/R+f*(np.arcsinh((t-c)/eps)-a)/(b-a)
    for _ in range(100): m=(lo+hi)/2;k=F(m)<x;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    v=hi;v[0]=0;v[-1]=R;return v,1/((1-f)/R+f/(b-a)/np.sqrt((v-c)**2+eps**2))/(N-1)
def ser(*a):
    H=np.zeros((len(a),len(a[0])))
    for i,x in enumerate(a): H[i]=x
    return H
def ok(v,vp,h): return run(v,vp,h[None],False,False)[3]==-1
def thr(v,vp,h,tol=1e-9):
    a=.3/np.ptp(h)
    if ok(v,vp,a*h):
        while ok(v,vp,a*h): a*=1.8
        lo,hi=a/1.8,a
    else:
        while not ok(v,vp,a*h): a/=1.8
        lo,hi=a,a*1.8
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m<=lo or m>=hi: break
        if ok(v,vp,m*h): lo=m
        else: hi=m
    return lo
if __name__=='__main__':
    import sys,time;sys.path.insert(0,'../review_scan');import dn
    f=lambda v:v*np.exp(-((v-1.2)/.35)**2)
    v,vp=lin(3.,401);s0=thr(v,vp,f(v));v2=np.linspace(0,3,3201);print('threshold s4 N=401',s0,'N=801',thr(*lin(3.,801),f(lin(3.,801)[0])))
    for x in (.6,.95,.99):
        p=[]
        for N in (201,401,801,1601):
            v,vp=lin(3.,N);t=time.time();k=run(v,vp,ser(x*s0*f(v)),False,False)[2][0];t=time.time()-t;p.append(k[[(N-1)//2,3*(N-1)//4,N-1]])
        d=[dn.run(np.linspace(0,3,N),x*s0*f(np.linspace(0,3,N)))[2][[(N-1)//2,3*(N-1)//4,N-1]] for N in (1601,3201)]
        print(x,'K s4',p[-1],'diffs',[abs(p[i]-p[i+1]).max() for i in range(3)],'dn 3201 - s4',abs(d[1]-p[-1]).max(),'dn 1601',abs(d[0]-p[-1]).max(),'t %.2f'%t)
    v,vp=lin(3.,201);h=.9*s0*f(v);d=np.cos(3*v);e=1e-3;A=run(v,vp,ser(h,d,0*h,0*h));P,Z,Q=[run(v,vp,ser(h+q*d))[2][0] for q in (e,0,-e)]
    print('jet check: K1',abs(A[2][1]-(P-Q)/2/e).max(),'of',abs(A[2][1]).max(),'K2',abs(A[2][2]-(P+Q-2*Z)/2/e/e).max(),'of',abs(A[2][2]).max())
