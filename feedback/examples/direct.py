"""Direct global Newton from random center functions (no condition on <a>). usage: direct.py CLASS N. Hits must survive two refinements. data/direct_CLASS.jsonl, resumable."""
import warnings; warnings.filterwarnings('ignore')
from search import *
def J(a):
    s,alt=a; o=dict(seed=s)
    try:
        S,y=start(s+500000,alt); r=np.random.default_rng(s); y[:S.nc]*=min(1,3/np.linalg.norm(y[:S.nc])); g=(16,40) if alt else (25,40); p=Prob(*g,alt=alt); w=from_center(p,S.center(y,160),np.exp(y[S.nc]),L=10.,dr=0. if alt else y[S.nc+1])
        if w is None: o['st']='no interior'; return o
        v,rr,ok=p.newton(w,tol=1e-9,it=60)
        if not ok: o['st']='no convergence'; return o
        o['st']='raw'; o['raw']={k:float(x) for k,x in info(p,v).items()}; q=p
        for g in (((24,52),(36,64)) if alt else ((41,52),(61,64))):
            p2=Prob(*g,alt=alt); v,rr,ok=p2.newton(resample(q,v,p2),tol=1e-9,it=40); q=p2
            if not ok: return o
            o['st']='refined'; o.setdefault('ref',[]).append({k:float(x) for k,x in info(q,v).items()})
        if abs(o['ref'][0]['P']/o['ref'][1]['P']-1)<5e-3: o['st']='confirmed'
    except Exception as e: o['st']=repr(e)[:60]
    return o
if __name__=='__main__':
    from collections import Counter
    alt=sys.argv[1]=='alt'; fn=f'data/direct_{sys.argv[1]}.jsonl'; done={json.loads(l)['seed'] for l in open(fn)} if os.path.exists(fn) else set()
    with Pool(int(os.environ.get('NP','8'))) as P,open(fn,'a') as f:
        for r in P.imap_unordered(J,[(s,alt) for s in range(int(sys.argv[2])) if s not in done],4): f.write(json.dumps(r)+'\n'); f.flush()
