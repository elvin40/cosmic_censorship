"""Zeros of gamma in (0,1) for K near and away from 1/3, compared with the rate 1-K where gamma has a pole with residue ~ c(K)."""
import numpy as np
from evans import gamma,params
def zeros(K,l1=5.,M=8.):
    q,ka=params(K)
    poles=sorted({round(1-q*(i+ka*j),12) for i in range(12) for j in range(60) if 0<=1-q*(i+ka*j)<=1.0000001}|{0.})
    out=[]
    L=[]
    for a,b in zip(poles[:-1],poles[1:]):
        if b-a<1e-7: continue
        x=a+(b-a)*np.r_[1e-3,np.linspace(.01,.99,40),.999]; L.append(x)
    L.append(np.linspace(1.001,2,60)); allx=np.concatenate(L); G,c,l0,res=gamma(K,allx,l1,M); k=0
    for x in L:
        g=G[k:k+len(x)];k+=len(x)
        for i in np.where(g[:-1]*g[1:]<0)[0]:
            lo,hi,gl=x[i],x[i+1],g[i]
            for _ in range(5):
                y=np.linspace(lo,hi,12);gy=gamma(K,y,l1,M)[0];m=np.where(gy[:-1]*gy[1:]<=0)[0][0];lo,hi=y[m],y[m+1]
            out.append((lo+hi)/2)
    return c,out,res
if __name__=='__main__':
    print('K | c(K) | zeros of gamma in (0,2) | (lam-(1-K))/(K-1/3) for the zero nearest 1-K | mismatch')
    for K in (.11,.21,.3,.32,.33,.333,.3337,.335,.34,.36,.4,.45,.48):
        c,z,res=zeros(K); s=min(z,key=lambda a:abs(a-1+K)) if z else np.nan
        print('%.4f %+.5e'%(K,c),['%.6f'%a for a in z],'%.4f'%((s-1+K)/(K-1/3)),'%.0e'%res,flush=True)
