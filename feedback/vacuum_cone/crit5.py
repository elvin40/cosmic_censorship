# Critical collapse of the biaxial 4+1 vacuum system in Bondi coordinates (grid = ingoing rays).
# h = r B_r + 3B/2.  Double precision, no error bounds.  usage: crit5.py N
import numpy as np, sys, time
S2=np.sqrt(2)
rho=lambda B:(4*np.exp(-2*B)-np.exp(-8*B))/3
Wp=lambda B:4/3*(np.exp(-2*B)-np.exp(-8*B))
def geom(r,h):
    d=np.diff(r); sl=np.diff(h)/d; al=h[:-1]-sl*r[:-1]
    I=al*2/3*(r[1:]**1.5-r[:-1]**1.5)+sl*2/5*(r[1:]**2.5-r[:-1]**2.5)     # h linear between nodes
    B=np.concatenate([[2/7*h[0]*r[0]**1.5],I]).cumsum()/r**1.5              # h ~ r^2 at the center
    th=h-1.5*B                                                              # r B_r
    f=2*th**2/r
    K=np.concatenate([[th[0]**2/2],(f[1:]+f[:-1])/2*d]).cumsum()            # log g
    g=np.exp(K); w=rho(B)*g
    H=np.concatenate([[r[0]**2],(w[1:]+w[:-1])/2*(r[1:]**2-r[:-1]**2)]).cumsum()/r**2  # gbar
    return B,th,g,H
def rhs(r,h):
    B,th,g,H=geom(r,h)
    return -H/2,((2*g*rho(B)-1.5*H)*th-g*Wp(B))/(2*r),(B,th,g,H)
def data(p,N,rout):
    r=np.linspace(0,rout,N+1)[1:]
    b=lambda x:p*x**2*np.exp(-x**2); db=lambda x:p*(2*x-2*x**3)*np.exp(-x**2)
    return r,r*db(r)+1.5*b(r)
def evolve(p,N,rout,rec=None,umax=50,stopA=0.03,label=False):
    r,h=data(p,N,rout); lab=r.copy(); u=0.; n=0
    while True:
        dr,dh,(B,th,g,H)=rhs(r,h); A=H/g
        if not np.isfinite(A).all() or A.min()<stopA: return 1,u,lab[0]
        if np.abs(h).max()<0.02 and A.min()>0.99: return -1,u,lab[0]
        if rec is not None: rec(u,r,h,B,th,g,H,lab)
        du=0.35*np.min(np.diff(r)/(H[1:]/2+H[:-1]/2)*1.0)
        du=min(du,1.0*r[0]/H[0]) if r[0]>0.6*(r[1]-r[0]) else du
        r1,h1=r+du*dr,h+du*dh
        k=r1>0.25*(r1[1]-r1[0]) if len(r1)>1 else r1>0
        if k.sum()<8: return -1,u,lab[0]
        if not k.all(): r,h,dr,dh,r1,h1,lab=[q[k] for q in(r,h,dr,dh,r1,h1,lab)]
        d2,e2,_=rhs(r1,h1)
        r,h=r+du/2*(dr+d2),h+du/2*(dh+e2)
        k=r>0.25*(r[1]-r[0])
        if not k.all(): r,h,lab=r[k],h[k],lab[k]
        if len(r)<8: return -1,u,lab[0]
        u+=du; n+=1
        if len(r)<N//2:                                       # double the number of rays, cubic midpoints
            def mid(q):
                m=(9*(q[1:-2]+q[2:-1])-q[:-3]-q[3:])/16
                return np.concatenate([[(3*q[0]+6*q[1]-q[2])/8],m,[(3*q[-1]+6*q[-2]-q[-3])/8]])
            def dbl(q):
                o=np.empty(2*len(q)-1); o[::2]=q; o[1::2]=mid(q); return o
            r,h,lab=dbl(r),dbl(h),dbl(lab)
        if n>60000: return 0,u,lab[0]
def bisect(N,rout,lo,hi,n):
    for _ in range(n):
        m=(lo+hi)/2; o,u,l=evolve(m,N,rout)
        if o>0: hi=m
        else: lo=m
        if hi-lo<1e-15*hi: break
    return lo,hi,u,l
if __name__=='__main__':
    N=int(sys.argv[1]); t0=time.time()
    for p in(.1,.3,.6,1.,1.5,2.,3.): print(p,evolve(p,N,3.),round(time.time()-t0,1),flush=True)
    for p in(-.1,-.2,-.3,-.5,-.8): print(p,evolve(p,N,3.),round(time.time()-t0,1),flush=True)
