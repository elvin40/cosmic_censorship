"""Smooth data h = s*(-1/2)log((V0-v)^2+w^2)*cutoff, s tuned to threshold: longest interval of nondecreasing K_c in L=-log(1-y/V) against w."""
import sys;sys.path.insert(0,'../refcode')
from crit import *
N=int(sys.argv[1]);V0=1.6;R=2.4
cut=lambda v:np.where(v<R,np.exp(-(np.maximum(v-1.9,0)/.25)**2),0)
for w in (1e-3,1e-4,1e-5):
    f=lambda v:-.5*np.log(((v-V0)**2+w*w)/V0**2)*cut(v)
    v,vp=clus(R,N,V0,w);h=f(v);t=thr(v,vp,h,1e-14);A,E,C,T,last,n=go(v,vp,t*(1-1e-12)*h);K=Klog(E,vp[::2])[0];y=v[::2];j=int(np.argmax(K[:-2]));V=y[j]
    q=(y<V)&(y>.3*V);L=-np.log(1-y[q]/V);kk=K[q];b=(0,0,0);i=0
    for m in range(1,len(kk)+1):
        if m==len(kk) or kk[m]<kk[m-1]-1e-6:
            if L[m-1]-L[i]>b[0]: b=(L[m-1]-L[i],L[i],kk[m-1]-kk[i])
            i=m
    print('w %.0e s %.6f k^2 %.4f V %.6f longest nondecreasing: length %.2f from L=%.2f rise of K_c %.2f (max K %.2f, err %.1e)'%(w,t,t*t,V,*b,K[j],np.nanmax(C[:max(j-3,1),3])),flush=True)
    S=np.gradient(kk,L);e=L<=b[0]+b[1];print('   resolved to L=%.2f; min slope after the window %.2f; K_c at L=0.5,1,2,..: '%(L[-1],S[~e].min() if (~e).any() else np.nan),np.round(np.interp(np.r_[.5,np.arange(1,L[-1])],L,kk),2),'nu/V-V0 %.1e'%(V-V0),flush=True)
