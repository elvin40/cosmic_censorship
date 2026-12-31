"""Search aimed at the statements themselves with low floors. Targets: K,T,L = d log X/d log s (floors 1e-4), E = kappa/(exp(K)-1).
Bases of search3.py plus shell (narrow pulses at 0.5..1.5, rays to 8), two (core pulses 0.3..1 and outer pulses 3..6), dss (log-periodic around a ray)."""
import csv,time
from multiprocessing import get_context
import search as S, search3 as S3
from red import *
o3=S3.basis
def basis(b,N):
    if b=='shell': r=grid(8.,N,(1.,),eps=.05,frac=.6);B=[G(r,c,w) for c in np.linspace(.5,1.5,7) for w in (.04,.12)]
    elif b=='two': r=grid(7.,N);B=[G(r,c,.15) for c in np.linspace(.3,1.,5)]+[G(r,c,.25) for c in np.linspace(3,6,8)]
    elif b=='dss':
        r=grid(4.,N,(2.,),eps=1e-3,frac=.6);y=np.log(np.abs(r-2)+1e-3);e=np.exp(-((r-2)/1.2)**2);B=[q_(k*y)*e*(r<2 if side else r>=2) for k in (.9,1.8,3.6) for q_ in (np.cos,np.sin) for side in (0,1)]+[e,G(r,.8,.3)]
    else: return o3(b,N)
    return r,np.array(B)
S.basis=basis;FL=1e-4;M=900
def slopes(r,h,t,d=.01):
    a=q(r,h*(1-d));b=q(r,h*(1+d));n=min(a[1],b[1])-3;j=np.arange(len(r)//25,max(n,0))
    if len(j)<5: return (99.,0,0)
    L=np.log((1+d)/(1-d));x,y={'K':lambda:(a[6][j],b[6][j]),'E':lambda:(a[6][j],b[6][j]),'T':lambda:(2*r[j]-a[5][j],2*r[j]-b[5][j]),'L':lambda:(np.log(a[9][j]),np.log(b[9][j]))}[t]()
    with np.errstate(all='ignore'): s=np.where(x>(.02 if t=='E' else FL),(y-x)/L/np.expm1((x+y)/2) if t=='E' else np.log(y/x)/L,99.)
    i=int(np.argmin(s));return float(s[i]),float(r[j[i]]),float(x[i])
def chain(z):
    b,t,seed,n=z;r,B=basis(b,M);F=f's4_{b}_{t}_{seed}.csv';W=[[float(x) for x in l] for l in csv.reader(open(F))] if os.path.exists(F) else []
    g=np.random.default_rng(seed*1000+len(W)+3);f=lambda a:slopes(r,a@B,t)[0]
    if W: k0=int(W[-1][0])+1;best,sig,a=W[-1][1],W[-1][2],np.array(W[-1][3:])
    else:
        k0=0;best=1e9
        for i in range(80):
            x=g.normal(size=len(B))*10**g.uniform(-2,-.3);y=f(x)
            if y<best:a,best=x,y
        sig=.3
    with open(F,'a',newline='') as fh:
        for k in range(k0,n):
            m=g.random(len(a))<g.choice([.2,1.]);x=(a+m*sig*g.normal(size=len(a))*np.abs(a).max()*.5)*np.exp(.3*sig*g.normal());y=f(x)
            if y<best-1e-9:a,best=x,y;sig=min(1,sig*1.5)
            else:sig=max(.005,sig*.96)
            if k%25==24:csv.writer(fh).writerow([k,best,sig]+list(a));fh.flush()
    return b,t,seed,round(best,5),[tuple(round(y,5) for y in (lambda rr,BB:slopes(rr,a@BB,t))(*basis(b,k))) for k in (900,1800,3600)]
if __name__=='__main__':
    n=int(sys.argv[1]);t0=time.time()
    with get_context('fork').Pool(12) as p:
        for q_ in p.imap_unordered(chain,[(b,t,0,n) for t in 'KLTE' for b in ('shell','two','step','dss','lin','pow')]): print(q_,round(time.time()-t0),flush=True)
