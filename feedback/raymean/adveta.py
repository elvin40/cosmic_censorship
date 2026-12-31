"""Optimizer aimed at the eta part. Objective 'eta': min over rays of (eta part)/(K(K+T)). Objective 'ratio': min over rays of (eta part)/max(-(entropy part),1e-3 K^2); (G) fails iff this ratio is <1 with a negative entropy part."""
import sys,json,os,zlib,core2;from core2 import run,thr;import numpy as np;import adv
def basis(b,v):
    if b=='pow': return np.array([1-(1-v)**n for n in (1,2,3,4,6,8,12,18,27,40)]).T        # change of the field near the center, then constant
    if b=='inout': return np.array([np.exp(-((v-c)/w)**2) for c,w in ((0,.03),(.05,.03),(.1,.04),(.17,.05),(.25,.06),(.75,.06),(.83,.05),(.9,.04),(.95,.03),(1,.03))]).T   # weak/strong near the center and far out, empty between
    return adv.basis(b,v)
def parts(R): K,k,T,Q=R;return k/2-Q,Q-K-T,K*(K+T)
def obj(R,o):
    n=R.shape[1];K=R[0];ok=(K>1e-4)&(np.arange(n)>=n//8);e,h,m=parts(R)
    if not ok.any(): return 9e9,0
    q=np.where(ok,e/np.where(ok,m,1) if o=='eta' else e/np.maximum(-h,1e-3*np.where(ok,m,1)),9e9);j=int(q.argmin());return float(q[j]),j
def ev(c,b,v,x,o,B=None,it=14):
    g=(basis(b,v) if B is None else B)@c;g=g-g[0];p=np.ptp(g)
    if p<1e-9: return 9e9,0,None
    g/=p;s=thr(v,g,it);n,R,_=run(v,x*s*g)
    return (9e9,0,None) if n<len(v) else (*obj(R,o),R)
def task(a):
    o,b,x=a;v=np.linspace(0,1,161);B=basis(b,v);rng=np.random.default_rng(zlib.crc32(repr(a).encode()));f,c=adv.cma(lambda q:ev(q,b,v,x,o,B)[0],10,rng,55);r=[]
    for N in (321,641):
        q,j,R=ev(c,b,np.linspace(0,1,N),x,o,None,24)
        if R is None: r.append(None);continue
        e,h,m=parts(R[:,j]);r.append([q,j/(N-1),R[0,j],e/m,h/m,(e+h)/m])
    return dict(o=o,b=b,x=x,f161=f,fine=r,c=list(map(float,c)))
if __name__=='__main__':
    import multiprocessing as mp;F='adveta.jsonl';done={(d['o'],d['b'],d['x']) for d in map(json.loads,open(F))} if os.path.exists(F) else set()
    T=[t for t in ((o,b,x) for x in (.3,.9,.99) for o in ('eta','ratio') for b in ('inout','pow','log0','log1','shell','osc')) if t not in done]
    with mp.get_context('fork').Pool(4) as p:
        for d in p.imap_unordered(task,T): open(F,'a').write(json.dumps(d)+'\n');print(d['o'],d['b'],d['x'],'%.4f'%d['f161'],[None if q is None else np.round(q,4).tolist() for q in d['fine']],flush=True)
