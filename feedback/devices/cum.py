"""random attack on the once-integrated defect of model A: D_c(y,v)=int_0^y d dy' >= 0; printed value D_c/(e^K-1)/(2(1-lam)) (weak limit W4/W2^2)"""
import numpy as np,sys;from dual import *
from multiprocessing import Pool
def mc(v,p,s,T=1e-20):
    N=len(v);P=np.concatenate([[0],np.cumsum(.5*(p[1:]+p[:-1])*np.diff(v))]);h0=(P+v*p)*s+0j
    _,K,last=run(v,p*s+0j,1.,1.,1.,True)
    if last<N-1: return 9,0,0
    KR=K.real;w=-np.expm1(-KR);R0=cones(v,KR+0j,h0,'A').real;R=cones(v,-np.log1p(-w*(1+1j*T)),h0*(1+.5j*T),'A');d=R.imag/T-R0*np.exp(KR)
    c=np.cumsum(.5*(d[1:]+d[:-1])*np.diff(v)[:,None],0);I,J=np.triu_indices(N,1);g=(I>=6)&(J-I>=6)&(KR[I,J]>1e-6);I=I[g];J=J[g]
    # last rows: diagonal entries of earlier rows vanish; c uses only rows <= y < v
    q=c[I-1,J]/np.expm1(KR[I,J])/(2*w[I,J]);b=np.argmin(q);return q[b],v[I[b]],v[J[b]]
def prof(seed,v):
    r=np.random.default_rng(seed);k=seed%4;p=0*v
    for _ in range(r.integers(1,6)):
        a=r.normal()
        if k==0: c=r.uniform(.05,.95);w=r.uniform(.03,.3);p=p+a*np.exp(-((v-c)/w)**2)
        elif k==1: p=p+a*np.cos(r.uniform(0,15)*v+r.uniform(0,6))
        elif k==2: x=10**r.uniform(-1.5,0);p=p+a/(1-v+x)**r.uniform(.5,2)*x
        else: x=10**r.uniform(-1.5,0);p=p+a/(v+x)**r.uniform(.5,2)*x
    return p/np.max(abs(p))
def job(sd):
    o=[]
    for N in(81,161):
        v=np.linspace(0,1,N);p=prof(sd,v);s=thr(v,p);o+=[mc(v,p,s*f) for f in(.1,.6,.95)]
    return sd,o
if __name__=='__main__':
    with Pool(3) as P: R=P.map(job,range(400),chunksize=4)
    for a,f in enumerate((.1,.6,.95)):
        R.sort(key=lambda r:r[1][3+a][0]);print('amplitude',f);[print('  seed',r[0],'81:',np.round(r[1][a],4),'161:',np.round(r[1][3+a],4)) for r in R[:5]]
