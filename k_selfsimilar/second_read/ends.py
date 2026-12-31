"""Convergence with cone cutoff and center start; behavior near k^2 = 1/3; sign-change count."""
import numpy as np
from mode2 import run,root
print('convergence of the rate: (le,x0)=(14,1e-4),(18,3e-5),(20,1e-5)')
for K in (.001,.01,.1,.3,.33): print(K,*[f'{root(K,le=l,x0=x):.10f}' for l,x in ((14,1e-4),(18,3e-5),(20,1e-5))],flush=True)
print('sign changes of D on lam in [0,30], 61 samples')
for K in (.001,.01,.1,.2,.3,.33):
    L=np.r_[np.linspace(0,1,41),np.geomspace(1.1,30,20)] if K>.02 else np.r_[0,K*np.linspace(.5,4,20),np.linspace(5*K,1,20),np.geomspace(1.1,30,20)]
    d=np.array([run(K,x)['D'] for x in L]);i=np.nonzero(np.diff(np.sign(d)))[0];print(K,[(round(L[j],5),round(L[j+1],5)) for j in i],flush=True)
print('near 1/3: K, rate, (rate-2K)/(1/3-K) | a0/A0 of the mode, a0/A0 of the v-shift G_{-K} | max gauge-invariant |I| of the mode (center size 1), same/(1/3-K) | D(-1) cutoffs le=14,18,22, formula')
for K in (.1,.2,.3,.32,.33,.333,.3333):
    kw=dict(le=18.,x0=3e-5);la=root(K,**kw);d=run(K,la,dense=True,**kw);k=np.sqrt(K);q=1-K
    b1,b2=d['b'];u=np.array([b2,-b1]);u/=np.abs(u).max();A0,a0=u@d['Wr'][:,0],u@d['Wr'][:,1]
    m=0;al=(la-1)/q
    for l in np.linspace(.01,8,400):
        Y=d['sol'](l);v=(u[0]*Y[5:10]+u[1]*Y[10:15])*np.exp(al*l)
        from mode2 import RHS
        Mp=RHS(k,la,*Y[:4],0,0,0,0,0)[2];m=max(m,abs(v[4]-Mp/(Y[2]+k*Y[0])*(v[2]+k*v[0])))
    r=[run(K,0.,le=l,x0=3e-5) for l in (14.,18.,22.)];form=-2*K**1.5/(1-K)*r[-1]['lam0']*r[-1]['c'];L0=r[-1]['lam0']
    print(K,f"{la:.8f} {(la-2*K)/(1/3-K):.4f} | {a0/A0:.5f} {(-1+q*L0)/(k+q*L0/k):.5f} | {m:.3e} {m/(1/3-K):.4f} |",*[f"{x['D']:.5e}" for x in r],f'{form:.5e}',flush=True)
print('beta2(-K) sign over the range',[round(run(K,1-K)['b'][1],4) for K in (.001,.01,.05,.1,.15,.2,.25,.3,.33)])
print('small K: (rate/2K-1)/K',[(K,round((root(K,le=18.,x0=3e-5)/2/K-1)/K,3)) for K in (.001,.003,.01,.03)])
