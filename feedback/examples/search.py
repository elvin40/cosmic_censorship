"""Random search. usage: search.py CLASS N0 N1  (CLASS alt|per). One JSON line per seed in data/search_CLASS.jsonl; finished seeds are skipped.
Stage 1: 5 harmonics (alt: 1,3,..,9; per: 1..5 and a drift), 120 points per period. Stage 2: 10 harmonics, 160 points. Stage 3: global collocation Newton at two resolutions."""
import warnings; warnings.filterwarnings('ignore')
from shoot import *; import json,time; from multiprocessing import Pool
def start(s,alt):
    r=np.random.default_rng(10**6*(not alt)+s); P=np.exp(r.uniform(np.log(.8),np.log(10.))); S=Shoot(5,120 if P<7 else 180,alt,L=max(12.,1.3*P)); e=r.choice([.5,1.,2.]); q=r.normal(size=(5,2))/((1+np.arange(5))**e)[:,None]
    if r.random()<.35: q[r.integers(1,4)]*=6           # another dominant harmonic
    A=np.exp(r.uniform(np.log(.4),np.log(5.))); return S,np.r_[q.ravel()*A/np.linalg.norm(q),np.log(P)]if alt else np.r_[q.ravel()*A/np.linalg.norm(q),np.log(P),r.normal()*.6*P*r.integers(0,2)]
def polish(y,S,alt,grids,L=12.):
    out=[]; v=None; q=None
    for g in grids:
        p=Prob(*g,alt=alt); w=None
        if v is not None: w=resample(q,v,p)
        else:
            c=S.center(y,400); w=from_center(p,c,np.exp(y[S.nc]),L=L,dr=0. if alt else y[S.nc+1])
        if w is None: return None,None,[]
        v2,rr,ok=p.newton(w,tol=1e-10,it=50)
        if not ok: out.append(None); v=None; continue
        v,q=v2,p; out.append({k:float(x) for k,x in info(p,v).items()})
    return q,v,out
def job(a):
    s,alt=a; t=time.time(); o=dict(seed=s)
    try:
        S,y=start(s,alt); o['P0']=float(np.exp(y[S.nc])); q=S.solve(y,max_nfev=40); o['r1']=float(np.linalg.norm(q.fun)); o['P1']=float(np.exp(q.x[S.nc])); y=q.x
        if o['r1']<.05:
            S2=Shoot(10,160 if o['P1']<7 else 240,alt,L=max(14.,1.3*o['P1'])); y=np.r_[y[:S.nc],np.zeros(S2.nc-S.nc),y[S.nc:]]; q=S2.solve(y,max_nfev=30); y=q.x; o['r2']=float(np.linalg.norm(q.fun)); z=S2.res(y,True); o['a2'],o['mu2']=(float(z[1]),float(z[2])) if z else (0,0); o['P2']=float(np.exp(y[S2.nc])); o['y']=[float(f'{z:.7g}') for z in y]
            if o['r2']<.02: p,v,o['sol']=polish(y,S2,alt,((20,44),(32,60)) if alt else ((31,44),(47,60)))
    except Exception as e: o['err']=repr(e)[:100]
    o['sec']=round(time.time()-t,1); return o
if __name__=='__main__':
    alt=sys.argv[1]=='alt'; os.makedirs('data',exist_ok=True); fn=f'data/search_{sys.argv[1]}{"_reg" if REG else ""}.jsonl'; done={json.loads(l)['seed'] for l in open(fn)} if os.path.exists(fn) else set()
    with Pool(int(os.environ.get("NP","12"))) as P,open(fn,'a') as f:
        for r in P.imap_unordered(job,[(s,alt) for s in range(int(sys.argv[2]),int(sys.argv[3])) if s not in done]): f.write(json.dumps(r)+'\n'); f.flush()
