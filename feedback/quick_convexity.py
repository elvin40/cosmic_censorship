import sys,numpy as np
sys.path.insert(0,'<repo>/feedback/review_scan')
from dn import run,grid
N=1201;v=grid(3.,N)
def data(kind):
    if kind==0: return v*np.exp(-((v-1.2)/.35)**2)
    if kind==1: return np.exp(-((v-1.0)/.3)**2)-.7*np.exp(-((v-2.0)/.25)**2)
    return np.sin(6*v)*np.exp(-((v-1.5)/.6)**2)
for kind in range(3):
    h0=data(kind);lo,hi=0.,50.
    for _ in range(40):
        m=(lo+hi)/2
        if run(v,m*h0)[0]==0: lo=m
        else: hi=m
    sig=np.linspace(0,(0.999*lo)**2,81)   # uniform in sigma=s^2
    K=np.array([run(v,np.sqrt(x)*h0)[2] for x in sig])  # Kc per ray
    E=np.exp(K)-1
    d2E=E[2:]-2*E[1:-1]+E[:-2];d2K=K[2:]-2*K[1:-1]+K[:-2]
    sc=np.abs(E).max(axis=0)+1e-300;sk=np.abs(K).max(axis=0)+1e-300
    j=slice(N//10,None)
    print('kind',kind,'s*=%.5f'%lo,'max K %.3f'%K.max(),
      'min d2(e^K-1)/scale %.2e'%(d2E/sc)[:,j].min(),'min d2K/scale %.2e'%(d2K/sk)[:,j].min(),
      'min dK %.2e'%(np.diff(K,axis=0)/sk)[:,j].min())
