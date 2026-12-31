"""As elog.py, but the domain ends at the ray v=1 where the logarithm is centered (R=1)."""
import sys,numpy as np
import dn
from elog import thr
def h0(r,e): return -.5*np.log((r*r-1)**2+e*e)
if __name__=='__main__':
    for e in (1e-2,1e-4,1e-6,1e-8,1e-10):
        for N in (801,1601,3201):
            v=dn.grid(1.,N,1.,e,.75);dist=1-v;h=h0(v,e);sR=thr(v,h);S=sR*np.r_[.03,np.arange(.1,.96,.05),.99,.999];R=[dn.run(v,s*h) for s in S];K=np.array([a[2] for a in R])
            K2=np.nanmax(K[0])/S[0]**2;j=slice(N//40,N);W=-np.expm1(-K)/S[:,None]**2;d=np.diff(W[:,j],axis=0)/W[:-1,j];sl=np.diff(np.log(K[:,j]),axis=0)/np.diff(np.log(S))[:,None]
            a=np.unravel_index(np.argmin(d),d.shape);b=np.unravel_index(np.argmin(sl),sl.shape)
            print('eps %.0e N %d s_R %.5f K2max %.3f Z %.3f max mu %.3f | W/s^2 min rel step %.3e at s/sR %.3f 1-v=%.2e K=%.3f | min dlogK/dlogs %.4f at s/sR %.3f 1-v=%.1e K=%.2e'%(e,N,sR,K2,sR**2*K2,R[-1][4],d.min(),S[a[0]]/sR,dist[j][a[1]],K[a[0],j][a[1]],sl.min(),S[b[0]]/sR,dist[j][b[1]],K[b[0],j][b[1]]),flush=True)
