"""Best non-converged candidates of search_alt with <a><0.47: refine 10->16->22 harmonics (no penalty), and compare with three threshold hits as control. data/recheck.jsonl"""
import warnings; warnings.filterwarnings('ignore')
from search import *
def J(a):
    kind,r=a; y=np.array(r['y']); nc=20; o=dict(kind=kind,seed=r['seed'],steps=[(10,r['P2'],r['r2'],r['a2'])])
    try:
        for K,n in ((16,240),(22,240)):
            S=Shoot(K,n,True,L=max(14.,1.3*np.exp(y[nc]))); y=np.r_[y[:nc],np.zeros(S.nc-nc),y[nc:]]; nc=S.nc; f0=float(np.linalg.norm(S.res(y))); q=S.solve(y,max_nfev=20); y=q.x; R=S.res(y,True); o['steps'].append((K,float(np.exp(y[nc])),float(np.linalg.norm(S.res(y))),float(R[1]) if R else None,f0))
    except Exception as e: o['err']=repr(e)[:60]
    return o
if __name__=='__main__':
    R=[json.loads(l) for l in open('data/search_alt_reg.jsonl')]; ok=lambda r:any(r.get('sol') or []); c=[r for r in R if ok(r)][:3]; b=sorted([r for r in R if r.get('r2',9)<1 and not ok(r) and .1<r["a2"]<.62 and r['P2']<9],key=lambda r:r['r2'])[:24]
    done={json.loads(l)['seed'] for l in open('data/recheck.jsonl')} if os.path.exists('data/recheck.jsonl') else set()
    with Pool(8) as P,open('data/recheck.jsonl','a') as f:
        for r in P.imap_unordered(J,[('control',r) for r in c if r['seed'] not in done]+[('candidate',r) for r in b if r['seed'] not in done]): f.write(json.dumps(r)+'\n'); f.flush()
