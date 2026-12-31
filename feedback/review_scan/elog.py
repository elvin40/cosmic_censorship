"""Test of (E) and (M3) with logarithmic data: h0 = -1/2 log((r^2-1)^2+eps^2) * exp(-(r/1.8)^8)  (smooth, even). L=log(1/eps) length scales near the ray v=1.
Prints K2max (from smallest s), s_R, Z=s_R^2 max K2, min over s pairs and rays of slopes: d log K/d log s, kappa/(e^K-1) (E: >=2)"""
import sys,numpy as np
sys.path.insert(0,'../redshift')
import dn
def h0(r,e): return -.5*np.log((r*r-1)**2+e*e)*np.exp(-(r/1.8)**8)
def thr(v,h):
    lo,hi=0.,.02
    while dn.run(v,hi*h)[0]==0: lo,hi=hi,hi*1.3
    while hi-lo>1e-6*hi:
        m=(lo+hi)/2
        if dn.run(v,m*h)[0]==0: lo=m
        else: hi=m
    return lo
if __name__=='__main__':
    for e in (1e-1,1e-2,1e-4,1e-6,1e-8):
        for N in (801,1601,3201):
            v=dn.grid(2.6,N,1.,e,.75);h=h0(v,e);sR=thr(v,h);S=sR*np.r_[.03,np.arange(.1,.96,.05),.99,.999];K=np.array([dn.run(v,s*h)[2] for s in S])
            K2=np.nanmax(K[0])/S[0]**2;j=slice(N//40,N-2);W=-np.expm1(-K)/S[:,None]**2;d=np.diff(W[:,j],axis=0)/W[:-1,j];sl=np.diff(np.log(K[:,j]),axis=0)/np.diff(np.log(S))[:,None]
            a=np.unravel_index(np.argmin(d),d.shape);b=np.unravel_index(np.argmin(sl),sl.shape)
            print('eps %.0e N %d s_R %.5f K2max %.3f Z %.3f | W/s^2 min rel step %.3e at s/sR %.3f v-1=%.2e K=%.3f | min dlogK/dlogs %.4f at s/sR %.3f v-1=%.1e K=%.2e'%(e,N,sR,K2,sR**2*K2,d.min(),S[a[0]]/sR,v[j][a[1]]-1,K[a[0],j][a[1]],sl.min(),S[b[0]]/sR,v[j][b[1]]-1,K[b[0],j][b[1]]),flush=True)
