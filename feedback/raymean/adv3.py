"""Stronger inequality kap/2 >= e^K-1+T on (i) all stored minimizers of adv.jsonl, adv2.jsonl, (ii) its own search (weak limit: <A4>/K2^2-1/2)."""
import adv,json,sys,os
from core import *
def m2(R): K,k,T=R;return np.where(K>0,(k/2-np.expm1(K)-T)/np.where(K>0,K*np.expm1(K),1),9.)
if sys.argv[1]=='post':
    out={}
    for F in ('adv.jsonl','adv2.jsonl'):
        for d in map(json.loads,open(F)):
            r=[]
            for N in (321,641):
                w=np.linspace(0,1,N);g=adv.basis(d['b'],w)@np.array(d['c']);g-=g[0];g/=np.ptp(g);s=thr(w,g,22);n,R,pk=run(w,d['x']*s*g);m=m2(R)[N//8:];r.append(m.min() if n==N else np.nan)
            out.setdefault(d['x'],[]).append(r)
    for x in sorted(out): a=np.array(out[x]);i=np.nanargmin(a[:,1]);print('stored minimizers, x=%.3f, n=%d, min at 321, 641 rays: %.4f %.4f'%(x,len(a),*a[i]),flush=True)
else:
    adv.margin=m2;adv.low.__globals__['margin']=m2;adv.GENS=60
    import multiprocessing;multiprocessing.set_start_method("fork",force=True);from multiprocessing import Pool
    F='adv3.jsonl';done={(d['b'],d['x'],d['r']) for d in map(json.loads,open(F))} if os.path.exists(F) else set()
    T=[(b,x,7) for x in (.6,.9,.99,.999) for b in ('cos','shell','log1','log0','step','mix')];T=[t for t in T if t not in done]
    with Pool(6) as p:
        for d in p.imap_unordered(adv.task,T): open(F,'a').write(json.dumps(d)+'\n');print(d['b'],d['x'],'%.4f'%d['f161'],[np.round(q,4).tolist() for q in d['fine']],flush=True)
