"""(a) constant a* of the first cone. (b) terms of the identity (3.1) for the counterexample P, A=r(1-lambda). (c) is 2SS''(1-S/(v-y))-S'^2 nondecreasing in v (sharp form as the propagated statement)?"""
from cex import *;from lemma2 import mn;from scipy.optimize import brentq
from lines2 import prof as pr,dire,thr
def Pv(w,S,v):
    N=len(v);i=np.arange(0,N,2)[:,None];dv=v[None]-v[i];M=(np.arange(N)[None]>=i+8)&(i>=4)&(S[:,0]>1e-7*dv)
    with np.errstate(all='ignore'):
        x=2*(w[:,0]*S[:,2]+S[:,0]*w[:,2])*(1-S[:,0]/dv)+2*S[:,0]*S[:,2]*(-w[:,0]/dv+S[:,0]/dv**2)-2*S[:,1]*w[:,1];b=2*(w[:,0]*S[:,2]+abs(S[:,0]*w[:,2]))+2*abs(S[:,1]*w[:,1]);z=np.where(M,x/b,np.inf)
    k=np.unravel_index(z.argmin(),z.shape);return '%.4f'%z[k],float(v[2*k[0]]),float(v[k[1]]),'fraction<0 %.4f'%((z<0)[M].mean())

def By(w,S,v):   # d/dy of (V1) quantity at fixed v, finite difference in y
    N=len(v);y=v[::2];B=w[:,0]*S[:,2]+S[:,0]*w[:,2]-S[:,1]*w[:,1];b=abs(w[:,0]*S[:,2])+abs(S[:,0]*w[:,2])+abs(S[:,1]*w[:,1]);i=np.arange(0,N,2)[:,None];M=((np.arange(N)[None]>=i+10)&(i>=4))[1:-1];D=(B[2:]-B[:-2])/(b[2:]+b[:-2]);return 'share of labels with d/dy<0: %.3f, most negative %.3f'%((D<0)[M].mean(),D[M].min())
for nm,p in (('P',P),('Q',Q)):
    for N in (601,1201): v,vp,Ar,E,C,ok=evolve(p,N);w,S=fields(Ar[:,0],vp);print('(c)',nm,N,Pv(w,S,v),By(w,S,v),flush=True)
for k in (0,1):
    for N in (301,601):
        v,vp=lin(1.,N);h=pr(k)(v);h=h-h[0];s=thr(v,vp,h,30);w,S=fields(go(v,vp,np.array([s*.5*h,s*.5*h,0*v]),store=1,jump=1e9)[0][:,0],vp);print('(d)',k,N,By(w,S,v),flush=True)
