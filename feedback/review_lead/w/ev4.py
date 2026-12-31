"""Bondi evolution on ingoing rays, no regridding, step size continuous in the data (a ray is dropped only when it hits the center): the initial rays are clustered logarithmically around the ray that reaches the center at the singular time.
dr/du=-gb/2, dh/du=(g-gb)(h-phi)/(2r) on a ray. Adapted from examples/thrmap.py and scan/ev.py (both untouched)."""
import sys; sys.dont_write_bytecode=True
import numpy as np, numba as nb
P0=3.445452402
@nb.njit(cache=True,error_model='numpy')
def geom(r,h,n,phi,g,gb):
    h0=h[0]+(h[0]-h[1])*r[0]/(r[1]-r[0]) if n>1 else h[0]; I=0.;L=0.;J=0.;rp=0.;hp=h0;qp=0.;gp=1.;mm=0.;im=0
    for i in range(n):
        d=r[i]-rp; I+=d*(h[i]+hp)/2; phi[i]=I/r[i]; t=h[i]-phi[i]; q=t*t/r[i]; L+=d*(q+qp)/2; g[i]=np.exp(L); J+=d*(g[i]+gp)/2; gb[i]=J/r[i]; m=1-gb[i]/g[i]
        if not m<=mm: mm=m;im=i
        rp=r[i];hp=h[i];qp=q;gp=g[i]
    return mm,im,h0
TH0=np.empty(0)
@nb.njit(cache=True,error_model='numpy')
def run(r,h,snap,mth=.9,rec=True,cflf=1.,th=np.empty(0)):
    """code 1 collapse (mu>=mth), 0 all rays reached the center, 9 failure; history columns u, h(center), max mu, r of max mu, number of lost rays, gb of last ray; snapshots (r,h) at first step with u>=snap[k]"""
    N=len(r);r=r.copy();h=h.copy();n=N;u=0.
    ph=np.empty(N);g=np.empty(N);gb=np.empty(N);p2=np.empty(N);g2=np.empty(N);b2=np.empty(N);r2=np.empty(N);h2=np.empty(N)
    H=np.zeros((60*N if rec else 1,7)); S=np.full((len(snap),2,N),np.nan); ks=0; code=9; it=0
    for it in range(60*N):
        mm,im,h0=geom(r,h,n,ph,g,gb)
        if rec: H[it,0]=u;H[it,1]=h0;H[it,2]=mm;H[it,3]=r[im];H[it,4]=N-n;H[it,5]=gb[n-1]
        while ks<len(snap) and u>=snap[ks]:
            S[ks,0,:n]=r[:n];S[ks,1,:n]=h[:n];ks+=1
        if not np.isfinite(mm): code=9;break
        if mm>=mth: code=1;break
        if n<=4: code=0;break
        duc=2*r[0]/((1+gb[0])/2); du=cflf*min(6*(r[1]-r[0]),16./N*r[n-1]/gb[n-1]*(N/n))
        for i in range(n): du=min(du,.4*r[i]/(g[i]-gb[i]+1e-300))   # ray spacing changes by at most about 20 % in one step
        hit=duc<=du
        if hit: du=duc
        if it<len(th): du=duc*th[it]; hit=th[it]==1.   # prescribed step fractions: the outcome is then a smooth function of the data
        for tr in range(40):
            for i in range(n):
                r2[i]=r[i]-du*gb[i]/2; h2[i]=h[i]+du*(g[i]-gb[i])*(h[i]-ph[i])/(2*r[i])
            s=1 if hit else 0
            m2=geom(r2[s:],h2[s:],n-s,p2,g2,b2)[0]
            bad=False
            for i in range(s,n-1): bad|=r2[i+1]-r2[i]<.5*(r[i+1]-r[i])
            if m2<.62 or it<len(th) or (not bad and abs(m2-mm)<.1*(1-mm)+.002): break
            du/=2; hit=False   # only close to a horizon
        for i in range(s,n):
            a=r2[i]; k2=(g2[i-s]-b2[i-s])*(h2[i]-p2[i-s])/(2*a); h2[i]=h[i]+du/2*((g[i]-gb[i])*(h[i]-ph[i])/(2*r[i])+k2); r2[i]=r[i]-du*(gb[i]+b2[i-s])/4
        n-=s
        for i in range(n): r[i]=r2[i+s];h[i]=h2[i+s]
        u+=du
        if rec: H[it,6]=1. if s else min(du/duc,.999999)
    return code,u,N-n,H[:it+1] if rec else H[:0],S
NS=np.empty(0)
def grid(R,N,c=None,eps=1e-2,frac=.85):
    if c is None: return np.arange(1,N+1)*R/N
    a,b=np.arcsinh(-c/eps),np.arcsinh((R-c)/eps); F=lambda x:(1-frac)*x/R+frac*(np.arcsinh((x-c)/eps)-a)/(b-a)
    y=np.arange(1,N+1)/N; lo=np.zeros(N);hi=np.full(N,float(R))
    for _ in range(80): m=(lo+hi)/2;k=F(m)<y;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    return (lo+hi)/2
def data(c,A,r):                                 # h=(r phi)_r, same family as thrmap.data
    e=np.exp(-r*r/2); f=[e,(r*r-1.5)*e*.8,(r**4/2-2.5*r*r+15/8)*e*.6]; d=[-r*e,.8*e*(2*r-r*(r*r-1.5)),.6*e*(2*r**3-5*r-r*(r**4/2-2.5*r*r+15/8))]; return A*sum(ci*(a+r*b) for ci,a,b in zip(c,f,d))
def pt(i,j,n=8.):
    x,y=np.array([i,j])/n*np.sqrt(2); r2=min(x*x+y*y,2.); z=1-r2/2; w=np.array([z,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]); return w/np.linalg.norm(w)
def bis(f,lo,hi,tol):
    while hi-lo>tol*abs(hi):
        m=(lo+hi)/2
        if m<=lo or m>=hi: break
        if f(m)==1: hi=m
        else: lo=m
    return lo,hi
def crit(c,N=2000,R=8.,A0=None,Amax=None,sched=((1e-3,1e-5),(1e-5,1e-8),(1e-8,3e-16)),fac=1.03,dat=data):
    """first threshold amplitude above A0, refined on grids clustered at the critical ray. Returns dict with A bracket, grid, histories of the last dispersing and collapsing runs."""
    r=grid(R,800); f=lambda A,r=r:run(r,dat(c,A,r),NS,.9,False)[0]; A=A0 or .3
    while f(A)!=1:
        A*=fac
        if A>(Amax or 40): return None
    if A==A0: return None
    lo,hi=bis(f,A/fac,A,1e-4)
    for eps,t in sched:
        q=run(r,dat(c,hi,r),NS,.9,False); v=r[min(q[2],len(r)-1)]; r=grid(R,N,v,eps); f=lambda A,r=r:run(r,dat(c,A,r),NS,.9,False)[0]
        w=max(hi-lo,1e-6*hi)
        while f(lo)==1: lo-=w;w*=2
        w=max(hi-lo,1e-6*hi)
        while f(hi)!=1: hi+=w;w*=2
        lo,hi=bis(f,lo,hi,t)
    a=run(r,dat(c,lo,r),NS); b=run(r,dat(c,hi,r),NS); return dict(c=c,lo=lo,hi=hi,r=r,a=a,b=b,v=r[min(b[2],len(r)-1)],us=b[1])
def extrema(U,C,p=.5):
    E=[]; up=None; lo=hi=0
    for j in range(1,len(C)):
        if C[j]>C[hi]: hi=j
        if C[j]<C[lo]: lo=j
        if up is not False and C[j]<C[hi]-p: E.append(hi); lo=j; up=False; hi=j
        elif up is not True and C[j]>C[lo]+p: E.append(lo); hi=j; up=True; lo=j
    return E
def show(q,k=40):
    H=q['b'][3];H=H[H[:,0]<q['us']-1e-14]; e=extrema(H[:,0],H[:,1]); T=-np.log(np.maximum(q['us']-H[:,0],1e-300))
    return [(round(float(H[j,0]),5),round(float(T[j]),2),round(float(H[j,1]),2),round(float(H[max(0,j-k):j+k,2].max()),2)) for j in e]
if __name__=='__main__':
    import time
    for c,N in ((pt(-4,1),1500),(pt(-4,1),3000)):
        t=time.time();q=crit(c,N);print(N,'A',q['lo'],'width',q['hi']/q['lo']-1,'u*',q['us'],'v',q['v'],'steps',len(q['b'][3]),'%.0fs'%(time.time()-t));print(show(q),flush=True)
