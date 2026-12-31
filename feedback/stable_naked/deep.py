"""exceptions of the census: longer range (finer clustering), 4801 and 9601 rays; local slopes of K_c on windows of one e-fold of V-y"""
from census import *
def deep(f,s,R,N):
    h=lambda v:s*f(v); V=None
    while V is None: v,vp=lin(R,N); a,b,*_=fitV(v,vp,h(v)); V=b if a>0 else None; R=R if a>0 else R*.8
    for eps in (.05,1e-2,2e-3,5e-4,1e-4,2e-5,5e-6,1e-6): v,vp=clus(min(R,4*V+.5),N,V,eps*V,.85); a,b,y,K,C=fitV(v,vp,h(v)); V=(a+b)/2
    L=-np.log(1-y/V); q=np.arange(1,-np.log(3*(b-a)/V)); return V,(b-a)/V,[round(float(np.polyfit(L[(L>=x)&(L<x+1)],K[(L>=x)&(L<x+1)],1)[0]),3) if ((L>=x)&(L<x+1)).sum()>3 else None for x in q]
if __name__=='__main__':
    for k in map(int,sys.argv[1:]):
        f,x=data(k); s=x*thr(f,6.,12 if k<200000 else 40)
        for N in (4801,9601): V,w,sl=deep(f,s,6.,N); print(k,'x %.5f N %d V %.7f width %.0e slopes per e-fold:'%(x,N,V,w),sl,flush=True)
