"""Adversarial search. For data h: slope of X(v;s) at s=1, d log X/d log s, X = K (K at arrival of ray v), T=2v-U(v), L=log sup_u gb(u,v). Weak field: slope 2. Slope < 0 refutes monotonicity.
Random-step descent on min over rays v (X above FL) of the slope, over amplitudes in three bases: log (12 pulses, centers log-spaced 0.25..12), lin (16 narrow pulses), osc (8 centers x cos,sin of a fast carrier).
search.py nsteps -> search_<basis>_<target>_<seed>.csv (resumed)"""
import csv,time
from multiprocessing import get_context
from red import *
N=500;FL=.02
def basis(b,N):
    if b=='log': R=16.;r=R*((np.exp(4*np.arange(1,N+1)/N)-1)/(np.exp(4)-1));B=[G(r,c,.35*c) for c in np.geomspace(.25,12,12)]
    elif b=='lin': R=6.;r=grid(R,N);B=[G(r,c,.2) for c in np.linspace(.4,5,16)]
    else:
        R=8.;r=grid(R,N);B=[]
        for c in np.linspace(.6,6.5,8):
            for f in (np.cos,np.sin): e=np.exp(-((r-c)/.4)**2);x=8*(r-c);p=f(x)*e*r**2/(1+r**2);B.append(np.gradient(r*p,r))
    return r,np.array(B)/np.array([np.abs(x).max() for x in B])[:,None]
def slopes(r,h,d=.01):
    a=q(r,h*(1-d));b=q(r,h*(1+d));n=min(a[1],b[1])-3;j=np.arange(len(r)//25,max(n,len(r)//25))
    if len(j)<5: return None
    f=lambda y:(a[y][j],b[y][j]);L=np.log((1+d)/(1-d));o={}
    for nm,(x,y) in dict(K=f(6),T=(2*r[j]-a[5][j],2*r[j]-b[5][j]),L=tuple(np.log(z) for z in f(9))).items():
        with np.errstate(all='ignore'): s=np.where(x>FL*(r[j] if nm=='T' else 1),np.log(y/x)/L,9.)
        i=int(np.argmin(s));o[nm]=(float(s[i]),float(r[j[i]]),float(x[i]))
    return o
def chain(z):
    b,t,seed,n=z;r,B=basis(b,N);F=f'search_{b}_{t}_{seed}.csv';W=[[float(x) for x in l] for l in csv.reader(open(F))] if os.path.exists(F) else []
    g=np.random.default_rng(seed*1000+len(W));f=lambda a:(lambda o:9. if o is None else o[t][0])(slopes(r,a@B))
    if W: k0=int(W[-1][0])+1;best,sig,a=W[-1][1],W[-1][2],np.array(W[-1][3:])
    else:
        k0=0;best=99
        for i in range(60):
            x=g.normal(size=len(B))*g.uniform(.05,.5);y=f(x)
            if y<best: a,best=x,y
        sig=.3
    with open(F,'a',newline='') as fh:
        for k in range(k0,n):
            m=g.random(len(a))<g.choice([.2,1.]);x=a+m*sig*g.normal(size=len(a))*(np.abs(a)+.03);y=f(x)
            if y<best-1e-9: a,best=x,y;sig=min(1,sig*1.5)
            else: sig=max(.01,sig*.96)
            if k%25==24: csv.writer(fh).writerow([k,best,sig]+list(a));fh.flush()
    o=[slopes(*(lambda rr,BB:(rr,a@BB))(*basis(b,M)))for M in (500,1000,2000)];return b,t,seed,round(best,4),[None if x is None else tuple(round(y,4) for y in x[t]) for x in o]
if __name__=='__main__':
    n=int(sys.argv[1]);t0=time.time()
    with get_context('fork').Pool(12) as p:
        for q_ in p.imap_unordered(chain,[(b,t,s,n) for s in range(2) for t in 'LTK' for b in ('log','lin','osc')]): print(q_,round(time.time()-t0),flush=True)
