"""Near-threshold run: past cone C (last ray that arrives late). Checks (1) G = gamma + log F(t)/F(0), gamma = int a_C dt; (2) record times of b - c't, b = t-gamma;
(3) no-trapping variance bound: sd of theta/kappa over [v, v+w] with w = int kappa dv <= r/16, for all inner rays v<=V. Read-only use of refcode/ref.py."""
import sys;sys.path.insert(0,'<repo>/feedback/refcode')
from ref import *;from crit import thr,cray
g=lambda v,c,w:np.exp(-((v-c)/w)**2)
for name,R,f in (('pulse',4.5,lambda v:v*g(v,1.2,.35)),('pair',5.2,lambda v:g(v,1.,.3)-.55*g(v,2.2,.5))):
  V=cray(R,f,601,.23,1e-8)[0]
  for N in (801,1601):
    v,vp=clus(R,N,V,1e-3*V,.75);s0=thr(v,vp,f(v),1e-15);s=s0*(1-1e-13)
    X0,k0=first(vp,np.atleast_2d(s*f(v)));A,E,C,T,last,n=go(v,vp,np.atleast_2d(s*f(v)),store=2)
    Kc=Klog(E,vp[::2])[0];j=2*int(np.nanargmax(Kc[:last//2]));H=j//2-6
    r=A[:H,1,0,j];m=A[:H,3,0,j];ka=A[:H,4,0,j]/vp[j];lam=(A[:H,0,0,j]+vp[j])/vp[j];F=1-2*m/r;a=(1-F)/F;t=np.log(r[0]/r)
    G=np.log(ka[0]/ka);gam=np.concatenate([[0],np.cumsum((a[1:]+a[:-1])/2*np.diff(t))]);b=t-gam
    e1=np.abs(G-gam-np.log(F/F[0])).max();e2=np.abs(-np.log(lam/lam[0])-gam).max()
    out=[]
    for c in (.05,.25,.45):
        P=b-c*t;M=np.maximum.accumulate(P);rec=np.diff(t)[(P[1:]>=M[1:]-1e-12)].sum()/t[-1];low=(M[-1]-M[0])/((1-c)*t[-1]);out.append('c=%.2f D=0 on %.2f of time (lower bound %.2f), max D %.2f'%(c,rec,low,(M-P).max()))
    big=0;cut=0
    for h in range(0,H,2):
        i=2*h;q=np.arange(i,j+1);k=A[h,4,0,q];rr=A[h,1,0,q];mm=A[h,3,0,q]
        # th^2 = 2 m_x k (outgoing constraint); sign lost, so use |th|: lower estimate of the sd, exact where th keeps one sign
        mx=np.gradient(mm);x=np.sqrt(np.maximum(2*mx/k,0));W=np.concatenate([[0],np.cumsum((k[1:]+k[:-1])/2)])
        for p in range(8,len(q)-6,max(1,len(q)//40)):
            e=np.searchsorted(W,W[p]+rr[p]/16)
            if e-p<6 or e>=len(q): continue
            w=k[p:e];mu=(w*x[p:e]).sum()/w.sum();sd=np.sqrt((w*(x[p:e]-mu)**2).sum()/w.sum())
            if sd>big: big=sd;cut=t[h]
    print(name,N,'V=%.5f t_end=%.2f gamma=%.2f slope=%.3f | id errors %.1e %.1e | a_C in [%.3f,%.3f] |'%(v[j],t[-1],gam[-1],gam[-1]/t[-1],e1,e2,a.min(),a.max()),'; '.join(out),'| max sd |theta|/kappa, w<=r/16: %.3f'%big,flush=True)
