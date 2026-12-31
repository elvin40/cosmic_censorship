"""High-frequency added field f=G((v-c)/w) sin(om v) on h=v (x=.5,.9): D/int theta_f^2-type norm; is the dust-limit response negative?"""
from mf import *
for N in (401,801):
    v=np.linspace(0,1,N);G=(N-1)//20;li=np.array([20])*G;lj=li
    for x in (.5,.9):
        H=v[None]*1.;H=H*x*thr(v,H)
        for c in (.1,.3,.6,.85,.95):
            o=[]
            for om in (0,20,50,100,150):
                f=np.exp(-((v-c)/.04)**2)*np.cos(om*(v-c));n=((f*f)[1:]*np.diff(v)).sum()
                _,K,k=resp(v,H,f[None],li,lj);_,_,k0=resp(v,0*H,f[None],li,lj);o.append((k[0,0]/n,k0[0,0]/n))
            print(N,x,'K %.3f'%K[0],'c',c,' '.join('om%d %.3f (flat %.3f)'%(om,*q) for om,q in zip((0,20,50,100,150),o)),flush=True)
