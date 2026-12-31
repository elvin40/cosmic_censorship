"""Search on the sharper statements. Targets (min over the sampled points, X above a floor FL):
C: kappa/(exp(2K)-1) at arrival, kappa=s dK/ds (conjecture >=1). Cu: the same at all (u,v) before arrival. Su: kappa/K at all (u,v) (weak field 2).
search2.py nsteps"""
import csv,time
from multiprocessing import get_context
from red import *
import search as S
N=700
def val(r,h,FL,d=.01,M=40):
    us=np.linspace(0,2*r[-1],M+1)[1:-1]
    a=run(r,h*(1-d),us,J0);b=run(r,h*(1+d),us,J0);n=min(a[1],b[1])-3;j0=len(r)//25
    if n<j0+5:return None
    L=np.log((1+d)/(1-d));sl=slice(j0,n);o={}
    Ka,Kb=np.vstack([a[6][None,sl],a[7][:,3,sl]]),np.vstack([b[6][None,sl],b[7][:,3,sl]]);uu=np.r_[-1,us]
    with np.errstate(all='ignore'):
        Km=(Ka+Kb)/2;ok=np.isfinite(Km)&(Km>FL);k=(Kb-Ka)/L;R1=np.where(ok,k/np.expm1(2*Km),99.);R2=np.where(ok,k/Km,99.)
    for nm,q_ in dict(C=R1[:1],Cu=R1,Su=R2).items(): i=np.unravel_index(np.argmin(q_),q_.shape);o[nm]=(float(q_[i]),float(uu[i[0]]),float(r[j0+i[1]]),float(Km[i]))
    return o
def chain(z):
    b,t,FL,seed,n=z;r,B=S.basis(b,N);F=f's2_{b}_{t}_{FL}_{seed}.csv';W=[[float(x) for x in l] for l in csv.reader(open(F))] if os.path.exists(F) else []
    g=np.random.default_rng(seed*1000+len(W)+7);f=lambda a:(lambda o:99. if o is None else o[t][0])(val(r,a@B,FL))
    if W: k0=int(W[-1][0])+1;best,sig,a=W[-1][1],W[-1][2],np.array(W[-1][3:])
    else:
        k0=0;best=1e9
        for i in range(60):
            x=g.normal(size=len(B))*g.uniform(.05,.5);y=f(x)
            if y<best:a,best=x,y
        sig=.3
    with open(F,'a',newline='') as fh:
        for k in range(k0,n):
            m=g.random(len(a))<g.choice([.2,1.]);x=a+m*sig*g.normal(size=len(a))*(np.abs(a)+.03);y=f(x)
            if y<best-1e-9:a,best=x,y;sig=min(1,sig*1.5)
            else:sig=max(.01,sig*.96)
            if k%25==24:csv.writer(fh).writerow([k,best,sig]+list(a));fh.flush()
    o=[]
    for M in (700,1400,2800): rr,BB=S.basis(b,M);v=val(rr,a@BB,FL);o.append(None if v is None else tuple(round(y,4) for y in v[t]))
    return b,t,FL,seed,o
if __name__=='__main__':
    n=int(sys.argv[1]);t0=time.time()
    with get_context('fork').Pool(12) as p:
        for q_ in p.imap_unordered(chain,[(b,t,FL,s,n) for s in range(1) for FL in (.1,.6) for t in ('C','Cu','Su') for b in ('log','lin','osc')]): print(q_,round(time.time()-t0),flush=True)
