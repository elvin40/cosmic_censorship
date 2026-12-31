"""Resonant coefficients of third_order/cubic.py sorted by PHYSICAL helicity = (label h)*(sign of the frequency sg)."""
import sys,numpy as np,itertools; sys.path.insert(0,'../third_order')
from cubic import wv,solve,rate
rng=np.random.default_rng(5)
def draw(N,phys):
    while True:
        th=rng.uniform(.3,2.6,N);ph=rng.uniform(0,6.28,N);sg=rng.choice([1,-1],N);rho=rng.uniform(.5,2,N)
        s=sum(sg[i]*rho[i]*(1-np.cos(th[i])) for i in range(N-1));r=-s/(sg[-1]*(1-np.cos(th[-1])))
        if .2<r<6: rho[-1]=r;break
    w=[wv(rho[i],th[i],ph[i],sg[i],phys[i]*sg[i]) for i in range(N)];return sg,[a for a,_ in w],[b for _,b in w]
for N in (2,3):
    for phys in itertools.product((1,-1),repeat=N):
        if phys[0]<0: continue
        d={}
        for _ in range(60):
            sg,ps,es=draw(N,phys);al,k,H,inv,R=solve(ps,[np.outer(e,e) for e in es]);lab=tuple(p*s for p,s in zip(phys,sg));same=len(set(lab))==1
            d.setdefault(same,[]).append(abs(rate(al,k,H,inv)))
        print("N=%d physical helicities"%N,phys,{("all labels equal" if q else "labels mixed"):"n=%d min %.1e median %.1e max %.1e"%(len(v),min(v),np.median(v),max(v)) for q,v in d.items()})
