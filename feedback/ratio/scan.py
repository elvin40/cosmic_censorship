"""Task 1,2: s-derivative version on all lines. results.jsonl, skip-if-done. key line|eps|N. eps=1-s/s*. Clustered at the singular ray for eps<=.01."""
import json,time
from data import *
from multiprocessing import get_context
def job(z):
    k,eps,N=z
    try:
        if k[:4]=='ref_' or k[:3] in('pow','log') or eps>.01: v=grid(k,N);c=None
        else: c,ex=centre(k,eps);v=grid(k,N,c,eps,ex)
        h=L[k][1](v+1e-300);t=1/(1-eps) if eps<0 else thr(v,h);s=summ(v,h*t*(1-eps))
        return dict(key='%s|%g|%d'%z,line=k,eps=eps,N=N,vstar=c,s0=t,**(s or {}))
    except Exception as e: return dict(key='%s|%g|%d'%z,line=k,eps=eps,N=N,error=repr(e)[:200])
if __name__=='__main__':
    F='results.jsonl';done={json.loads(l)['key'] for l in open(F)} if os.path.exists(F) else set()
    J=[(k,e,N) for N in map(int,sys.argv[1].split(',')) for e in map(float,sys.argv[2].split(',')) for k in L if (len(sys.argv)<4 or any(k.startswith(p) for p in sys.argv[3].split(','))) and '%s|%g|%d'%(k,e,N) not in done]
    with get_context('fork').Pool(6) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
