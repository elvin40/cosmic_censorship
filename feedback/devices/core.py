"""class: phi_v=0 for v<V1=0.4, labels y<=V1. X=r^e phi_v on the first cone is fixed, e from ~0 (ingoing null dust) to 1.5. smallest margin over labels, at fractions of the first amplitude with a singular ray before y=V1"""
import numpy as np;from fam import *
def go(v,X,s,e,i1):
    p=np.where(v>0,X*np.maximum(v,1e-9)**(-e),0)
    K,k,ok=run(v,p*s*(1+1e-20j),e,1.,1.,True)[0:3];last=ok;KK=k
    return KK.real,KK.imag*1e20,last>=i1
for N in(101,201):
    v=np.linspace(0,1,N);i1=int(.4*(N-1)+.5);z=np.clip((v-.4)/.6,0,1)
    for nm,X in(('plateau',np.tanh(z/.1)**2),('pulse',z**2*np.exp(-(z/.2)**2)),('two signs',z**2*np.sin(9*z)),('late',np.exp(-((z-.8)/.06)**2)*(z>0))):
        for e in(.001,.1,.25,.5,.75,1,1.5):
            hi=1.
            while go(v,X,hi,e,i1)[2]: hi*=2
            lo=0
            for _ in range(20):
                m=(lo+hi)/2
                if go(v,X,m,e,i1)[2]: lo=m
                else: hi=m
            o=[]
            for fr in(.03,.5,.9,.99):
                K,k,_=go(v,X,lo*fr,e,i1);M=marg(K,k)[1:i1+1];g=(K[1:i1+1]>1e-7)&(np.arange(N)[None]-np.arange(1,i1+1)[:,None]>=4);MM=np.where(g,M,9e9);a,b=np.unravel_index(np.argmin(MM),MM.shape);o.append('%.4f(%.2f,%.2f)'%(MM[a,b],v[a+1],v[b]))
            print(N,nm,'e',e,'s1 %.4f'%lo,*o,flush=True)
