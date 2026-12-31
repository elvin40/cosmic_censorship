import numpy as np
from modef import run,slope_a
from multiprocessing import Pool
def job(K):
    K=float(K);k=K**.5;ka=K/(1-K);a,lam,c=slope_a(K);form=-K*(1+ka)*2*k*lam*c/a**2
    Fs=[run(K,-1.,te=t)['F'] for t in (1e-5,1e-6,1e-7)]
    S=np.unique(np.r_[-1+K*np.array([0,.5,1,1.5,1.9,2.2,2.6]),np.linspace(-1+2.7*K,-K,6) if 2.7*K<1-K else [],-K,-K/2,0,K,.1,.3,1,3,10,30,100])
    R=[run(K,s) if s<=10 else run(K,s,x0=1e-6) for s in S];v=np.array([r['F'] for r in R]);b2=max(r['beta'][1] for r in R)
    i=np.nonzero(np.diff(np.sign(v)))[0]
    d=run(K,-K);d3=run(K,.5)
    return f"K={K:.5g} F(-1) te=1e-5,-6,-7: {Fs[0]:.5g} {Fs[1]:.5g} {Fs[2]:.5g} formula {form:.5g}; F(-K)={d['F']:.5g} formula {-d['beta'][1]*(1-2*K)*(1+ka)*c/a:.5g}; beta2(-K)={d['beta'][1]:.4g} max beta2={b2:.3g}; sign changes (s+1)/K {[(round((S[j]+1)/K,3),round((S[j+1]+1)/K,3)) for j in i]}"
if __name__=='__main__':
    with Pool(8) as p:
        for o in p.imap(job,[.001,.003,.005,.01,.02,.05,.08,.12,.15,.18,.22,.25,.27,.29,.31,.32,.33,.332,.333]): print(o,flush=True)
