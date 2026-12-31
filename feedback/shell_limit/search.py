"""minimize normalized margins over core data and amplitude fraction f of threshold (threshold by bisection on the same grid). checkpoint search.jsonl (key=args+start; skip if done).
data: (A) v-weighted spline in log v over a range e^LR with 1/r falloff; (B) sum of 4 free pulses in log v. argv: target family LR frac seed starts"""
from core import *;np.seterr(all="ignore");from scipy.optimize import minimize
FAR=5.
def prof(z,LR,fam):
    if fam=='A':
        nd=np.linspace(0,LR,len(z))
        return lambda v:(lambda r:np.interp(np.log(r),nd,z)/r*np.exp(-(v/np.exp(LR))**4))(np.sqrt(1+v*v))
    z=np.reshape(z,(-1,3))
    return lambda v:sum(a/np.exp(m)*np.exp(-((v/np.exp(m)-1)*np.exp(np.clip(w,-.5,2.2)))**2) for a,m,w in np.c_[z[:,0],np.clip(z[:,1],0,LR),z[:,2]])
def reg(v,vp,h,s):
    A,E,C,T,last,n=go(v,vp,s*h,jump=1e9);return last>=len(v)-1 and n==len(v) and np.nanmax(C[:,8])<.02
def thr(v,vp,h,it=22):
    a=1/np.ptp(h)
    while reg(v,vp,h,a) : 
        a*=1.6
        if a>1e6/np.ptp(h): return None
    lo=a/1.6
    while not reg(v,vp,h,lo): lo/=1.6
    hi=lo*1.6
    for _ in range(it):
        m=(lo+hi)/2
        if reg(v,vp,h,m): lo=m
        else: hi=m
    return lo
def ev(z,LR,fam,f,N,s=None):
    V=np.exp(LR+FAR);v,vp=grid2(V,N,1. if fam=='A' else .3);h=hof(prof(z,LR,fam),v)
    if not np.ptp(h)>1e-12: return None
    if s is None:
        t=thr(v,vp,h,14 if f<.95 else 26)
        if t is None: return None
        s=f*t
    o=quant(v,vp,h,s)
    if o is None: return None
    if o['cerr']>.003: return None
    y=o['y'];S=o['Sy'];sm=np.max(S[6:]/y[6:]);ok=(np.arange(len(y))>=6)&(y>.05)&(y<np.exp(LR+1.5))&(S>1e-3*sm*y);lc=np.log1p(S/y);o['mP']=(o['RP']-1)/np.log1p(sm);o['mT']=(o['RT']-1)/lc
    o['mC']=o['TC']/(8*S*lc);r=dict(s=float(s),N=N,L0=o['L0'],cerr=o['cerr'],Smax=float(sm))
    for k in ('mT','mP','mC','RT','RP','Gd'):
        q=np.where(ok&np.isfinite(o[k]),o[k],1e9);j=q.argmin();r[k]=[float(q[j]),float(y[j])]
    r['TCmin']=float(np.min(np.where(ok,o['TC']/S,1e9)));r['TSmin']=float(np.min(np.where(ok,o['TS'],1e9)));return r
if __name__=='__main__':
    tg,fam,LR,f,sd,ns=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);F='search.jsonl'
    done={r['key'] for r in map(json.loads,open(F))} if os.path.exists(F) else set()
    for q in range(ns):
        key='%s %s %g %g %d %d'%(tg,fam,LR,f,sd,q)
        if key in done: continue
        rng=np.random.default_rng([sd,q,int(LR),int(1e4*f)])
        if fam=='A': n=9;z=np.exp(rng.uniform(-.2,.4)*np.linspace(0,LR,n))*rng.normal(size=n);z/=np.abs(z).max()
        else: z=np.c_[rng.normal(size=4),rng.uniform(0,LR,4),rng.uniform(-.3,1.5,4)].ravel()
        def g(z):
            r=ev(z,LR,fam,f,241);return 1e3 if r is None else r[tg][0]
        for k in range(3):
            r=minimize(g,z,method='Powell' if k==1 else 'Nelder-Mead',options=dict(maxfev=400));z=r.x
        c=[ev(z,LR,fam,f,N) for N in (481,961)];open(F,'a').write(json.dumps(dict(key=key,tg=tg,fam=fam,LR=LR,f=f,fun=float(r.fun),z=z.tolist(),chk=c))+'\n')
        print(key,r.fun,[(a[tg],a['RT'],a['RP'],a['TCmin'],a['L0']) if a else 0 for a in c],flush=True)
