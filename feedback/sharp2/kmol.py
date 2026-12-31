"""Most favorable smooth data for an interval: k-family datum with the exterior of krace.py (b=2, no trapped sphere at s0), convolved with a Gaussian of width w. Threshold s0 of the domain [0,1.6], first singular ray V, race test, and local slope d log(s_y-s0)/d log(V-y):
weak regime 2k2/(1-k2), known threshold solution 4.36."""
from race2 import *
def mol(k2,w,b=2.):
    e=k2/(1-k2);f0=kfam(k2);h1=float(f0(np.array([1.]))[0]);f=lambda r:np.where(r<=1,f0(np.minimum(r,1.)),h1-b*np.minimum(1,(np.maximum(r-1,0)/.3)**e))
    u=np.linspace(-5,5,401);g=np.exp(-u*u);g/=g.sum();rr=np.unique(np.r_[np.linspace(0,1.8,4001),1+w*np.linspace(-12,12,2401)]);rr=rr[rr>=0];B=sum(gi*f(np.abs(rr+w*ui)) for gi,ui in zip(g,u));return CubicSpline(rr,B)
def job3(a):
    k2,w,N=a;f=mol(k2,w);R=1.6;v=np.unique(np.r_[np.linspace(0,R,401),1+w*np.linspace(-8,8,401)]);v=v[v>=0]
    for it in range(5):
        h=f(v);t=EL.thr(v,h,1e-15);c=v[np.nanargmax(dn.run(v,h*t)[2])];v=dn.grid(R,N,c,w*10.**-(.5+.5*it),.8)
    h=f(v);s0=EL.thr(v,h,1e-15);V=v[np.nanargmax(dn.run(v,h*s0)[2])];o=[]
    for d in 10**-np.arange(.4,7.1,.2):
        i=int(np.argmin(abs(V-v-d)));n=i+1
        if V-v[i]<=0 or N-i<30: break
        sy=EL.thr(v[:n],h[:n],1e-15);E=sy/s0-1
        if E<1e-12: break
        hit=lambda x:trap(v,h*s0*(1+x),i)[0];lo,hi=np.log(E)-20,np.log(E*(1-1e-5))
        if hit(np.exp(hi))==-1: o.append((V-v[i],E,9.));continue
        for _ in range(30):
            m=(lo+hi)/2
            if hit(np.exp(m))==-1: lo=m
            else: hi=m
        o.append((V-v[i],E,np.exp(hi)/E))
    o=np.array(o);sl=np.r_[np.nan,np.diff(np.log(o[:,1]))/np.diff(np.log(o[:,0]))]
    return 'k2 %.2f w %g N %d s0 %.6f V %.5f\n'%(k2,w,N,s0,V)+'\n'.join('   V-y %.1e  s_y/s0-1 %.2e  slope %.2f  rho %.3f'%(*q[:2],l,q[2]) for q,l in zip(o,sl))
if __name__=='__main__':
    J=[(k2,w,N) for N in (500,1000) for k2 in (.1,.2) for w in (1e-2,1e-3,1e-4)]
    with get_context('fork').Pool(8) as P,open('kmol.log','w') as fh:
        for r in P.imap(job3,J): print(r,file=fh,flush=True)
