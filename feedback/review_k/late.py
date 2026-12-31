import numpy as np
from modef import run
for K in (.01,.1,.2,.3,.33):
    for s in (10,100,1000,3000):
        d=run(K,float(s),x0=1e-5/s);D=d['F']/(1-K+s);print(f"K={K} s={s} D={D:.7f} A={d['Ainf']:.7f} (D-A)s/log s={(D-d['Ainf'])*s/np.log(s):.4f} beta1+A={d['beta'][0]+d['Ainf']:.2e} beta2*s/log s={d['beta'][1]*s/np.log(s):.4f} gamma1={d['gt'][0]/(1-K+s):.4f} gamma2={d['gt'][1]/(1-K+s):.5f}",flush=True)
