"""Bondi evolution on ingoing rays, adapted from ../examples/thrmap.py (evolve, geom). No regridding. dr/du=-gb/2, dh/du=(g-gb)(h-phi)/(2r) on a ray.
run(r,h) -> code (1 collapse mu>=mth, 0 all rays reached the center, 9 undecided), u, max mu over run, r and m at the last max mu, u at first mu>0.9 (-1 if none), number of rays left"""
import numpy as np, numba as nb
@nb.njit(cache=True,error_model='numpy')
def geom(r,h,n,phi,g,gb):
    h0=h[0]+(h[0]-h[1])*r[0]/(r[1]-r[0]) if n>1 else h[0]; I=0.;L=0.;J=0.;rp=0.;hp=h0;qp=0.;gp=1.;mm=0.;im=0
    for i in range(n):
        d=r[i]-rp; I+=d*(h[i]+hp)/2; phi[i]=I/r[i]; t=h[i]-phi[i]; q=t*t/r[i]; L+=d*(q+qp)/2; g[i]=np.exp(L); J+=d*(g[i]+gp)/2; gb[i]=J/r[i]; m=1-gb[i]/g[i]
        if not m<=mm: mm=m;im=i
        rp=r[i];hp=h[i];qp=q;gp=g[i]
    return mm,im,h0
@nb.njit(cache=True,error_model='numpy')
def run(r,h,mth=.99,cfl=8.):
    N=len(r);r=r.copy();h=h.copy();n=N;u=0.;pk=0.;u9=-1.
    ph=np.empty(N);g=np.empty(N);gb=np.empty(N);p2=np.empty(N);g2=np.empty(N);b2=np.empty(N);r2=np.empty(N);h2=np.empty(N)
    for it in range(60*N):
        mm,im,h0=geom(r,h,n,ph,g,gb); pk=max(pk,mm)
        if u9<0 and mm>.9: u9=u
        if not np.isfinite(mm): return 9,u,pk,r[im],0.,u9,n
        if mm>=mth: return 1,u,pk,r[im],mm*r[im]/2,u9,n
        if n<=4: return 0,u,pk,r[im],mm*r[im]/2,u9,n
        du=min(2*r[0]/((1+gb[0])/2),6*(r[1]-r[0]),2*cfl/N*r[n-1]/gb[n-1]*(N/n if n>0 else 1))
        for tr in range(40):                                        # halve the step when mu would jump: follows the formation of a small horizon
            for i in range(n):
                r2[i]=r[i]-du*gb[i]/2; h2[i]=h[i]+du*(g[i]-gb[i])*(h[i]-ph[i])/(2*r[i])
            s=1 if r2[0]<=.35*(r[1]-r[0]) else 0
            m2=geom(r2[s:],h2[s:],n-s,p2,g2,b2)[0]
            bad=False
            for i in range(s,n-1): bad|=r2[i+1]-r2[i]<.5*(r[i+1]-r[i])   # rays must not cross or bunch in one step
            if not bad and (m2<.5 or abs(m2-mm)<.1*(1-mm)+.002): break
            du/=2
        for i in range(s,n):
            a=r2[i]; k2=(g2[i-s]-b2[i-s])*(h2[i]-p2[i-s])/(2*a); h2[i]=h[i]+du/2*((g[i]-gb[i])*(h[i]-ph[i])/(2*r[i])+k2); r2[i]=r[i]-du*(gb[i]+b2[i-s])/4
        n-=s
        for i in range(n): r[i]=r2[i+s];h[i]=h2[i+s]
        u+=du
    return 9,u,pk,r[im],mm*r[im]/2,u9,n
def grid(R,N,cs=(),eps=3e-4,frac=.4):
    """N rays on (0,R]; a fraction frac is clustered logarithmically around each radius in cs"""
    if not len(cs): return np.arange(1,N+1)*R/N
    F=lambda x:(1-frac)*x/R+sum(frac/len(cs)*(np.arcsinh((x-c)/eps)-np.arcsinh(-c/eps))/(np.arcsinh((R-c)/eps)-np.arcsinh(-c/eps)) for c in cs)
    y=np.arange(1,N+1)/N; lo=np.zeros(N);hi=np.full(N,float(R))
    for _ in range(60): m=(lo+hi)/2;k=F(m)<y;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    return hi
def G(r,c,w):                                       # h of exp(-((r-c)/w)^2)+exp(-((r+c)/w)^2)
    a=np.exp(-((r-c)/w)**2);b=np.exp(-((r+c)/w)**2);return a+b-2*r/w**2*((r-c)*a+(r+c)*b)
def gauss(r,p,w): e=np.exp(-((r-1)/w)**2);return p*(3*r*r-2*r**3*(r-1)/w**2)*e
def bis(f,lo,hi,tol):
    """f(lo)=not collapse, f(hi)=collapse"""
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m<=lo or m>=hi: break
        if f(m)==1: hi=m
        else: lo=m
    return lo,hi
if __name__=='__main__':
    import time
    run(grid(1,50),0*grid(1,50))
    for w,R,p0 in ((.35,3.,.227777427554514),(.6,3.5,.274568455671042)):
        for N in (600,1200,2400):
            r=grid(R,N);t=time.time();a,b=bis(lambda p:run(r,gauss(r,p,w))[0],.8*p0,1.2*p0,1e-6);q=run(r,gauss(r,a,w));n=q[-1]
            c=[r[int(N-run(r,gauss(r,b,w))[-1])]];rr=grid(R,N,c);t1=time.time();a2,b2=bis(lambda p:run(rr,gauss(rr,p,w))[0],.8*p0,1.2*p0,1e-9)
            print(w,N,'uniform %.7f rel err %.2e | clustered at %.4f: %.9f rel err %.2e  pk %.3f  s %.1f %.1f'%(a,a/p0-1,c[0],a2,a2/p0-1,run(rr,gauss(rr,a2,w))[2],t1-t,time.time()-t1),flush=True)
