# quick test: is the blueshift RATE K_y(y,v) (not only the total K) nondecreasing in amplitude at fixed labels?
import sys,numpy as np,numba as nb
sys.path.insert(0,'review_scan')
from dn import rhs,grid
@nb.njit(cache=True)
def runrate(v,h0):
    N=len(v);h=h0.copy();K=np.zeros(N);k1=np.zeros(N);f1=np.zeros(N);k2=np.zeros(N);f2=np.zeros(N);hp=np.zeros(N);Kp=np.zeros(N);o=np.zeros(3)
    KD=np.zeros((N,N));KK=np.zeros((N,N))
    for i in range(N-1):
        rhs(v,h,K,i,N,k1,f1,o)
        if not (o[0]<.995): return 1,KD,KK
        KD[i,:]=k1;KK[i,:]=K
        d=v[i+1]-v[i]
        for j in range(i+1,N): hp[j]=h[j]+d*f1[j];Kp[j]=K[j]+d*k1[j]
        rhs(v,hp,Kp,i+1,N,k2,f2,o)
        for j in range(i+1,N): h[j]+=d*(f1[j]+f2[j])/2;K[j]+=d*(k1[j]+k2[j])/2
    return 0,KD,KK
N=601;v=grid(3.,N)
fam=[v*np.exp(-((v-1.2)/.35)**2),np.exp(-((v-1.0)/.3)**2)-.7*np.exp(-((v-2.0)/.25)**2),np.sin(6*v)*np.exp(-((v-1.5)/.6)**2)]
for k,h0 in enumerate(fam):
    lo,hi=0.,50.
    for _ in range(40):
        m=(lo+hi)/2
        if runrate(v,m*h0)[0]==0: lo=m
        else: hi=m
    ss=lo*np.array([.2,.4,.6,.8,.9,.95,.98,.995])
    R=[runrate(v,s*h0) for s in ss]
    for a in range(len(ss)-1):
        d=(R[a+1][1]-R[a][1]);sc=np.abs(R[a+1][1]).max()
        # normalized by s^2: rate/s^2 nondecreasing?
        d2=R[a+1][1]/ss[a+1]**2-R[a][1]/ss[a]**2;sc2=np.abs(R[a+1][1]/ss[a+1]**2).max()
        print(k,'s/s* %.3f->%.3f'%(ss[a]/lo,ss[a+1]/lo),'min d(rate)/scale %.2e'%(d.min()/sc),'frac neg %.3f'%((d<-1e-9*sc).mean()),'| min d(rate/s^2)/scale %.2e'%(d2.min()/sc2),'frac neg %.3f'%((d2<-1e-9*sc2).mean()),flush=True)
