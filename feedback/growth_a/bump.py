"""1) window means of a_C on threshold lines (claim: every long window has a fixed share of a_C).
2) exterior bump c*h^beta*eta((v-V)/(2h)) added to a datum just below threshold (it disperses): trapped sphere or not, with constraint check. Predicted border beta=e=mean/(1-mean)~0.6."""
import sys;sys.path.insert(0,'../refcode')
from ref import *;from crit import thr,cray
g=lambda v,c,w:np.exp(-((v-c)/w)**2)
eta=lambda z:np.where((z>0)&(z<1),np.exp(4-1/np.clip(z*(1-z),1e-9,1)),0.)
for name,R,f in (('pulse',4.5,lambda v:v*g(v,1.2,.35)),('pair',5.2,lambda v:g(v,1.,.3)-.55*g(v,2.2,.5))):
  V=cray(R,f,601,.23,1e-8)[0]
  for N in (801,1601):
    v,vp=clus(R,N,V,3e-5*V,.8);s=thr(v,vp,f(v),1e-15)*(1-1e-13);h0=s*f(v)
    A,E,C,T,last,n=go(v,vp,h0,store=2);K=Klog(E,vp[::2])[0];j=2*int(np.nanargmax(K[:last//2]));H=j//2-6
    r=A[:H,1,0,j];m=A[:H,3,0,j];a=(2*m/r)/(1-2*m/r);t=np.log(r[0]/r);G=np.r_[0,np.cumsum((a[1:]+a[:-1])/2*np.diff(t))]
    ts=np.linspace(0,t[-1],400);Gs=np.interp(ts,t,G);out=[]
    for L in (1,2,3.44,5): 
        k=int(L/(ts[1]-ts[0]));d=(Gs[k:]-Gs[:-k])/(ts[k]);out.append('L=%.2f min %.3f'%(L,d.min()))
    print(name,N,'V=%.6f t_end=%.2f mean a_C %.3f'%(v[j],t[-1],G[-1]/t[-1]),'; '.join(out),'max gap with a_C<0.2: %.2f'%max([0]+[np.ptp(q) for q in np.split(t,np.where(np.diff((a<.2).astype(int)))[0]+1) if len(q)>1 and np.interp(q.mean(),t,a)<.2]),flush=True)
    V0=v[j]
    for c in (.3,-.3):
      for beta in (0.,.2,.4,.8,1.5):
        row=[]
        for h in 10.**-np.arange(1,4.6,.5):
            q=one(v,vp,h0+c*h**beta*eta((v-V0)/(2*h)),trap=True) if 0 else go(v,vp,h0+c*h**beta*eta((v-V0)/(2*h)),trap=True)
            T=q[3];row.append('T(%.1e)'%T[2] if np.isfinite(T[0]) else ('reg' if q[4]>=N-1 else 'unr'))
        print('  c=%.1f beta=%.1f'%(c,beta),' '.join(row),flush=True)
