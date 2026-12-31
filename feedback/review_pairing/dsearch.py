"""Backgrounds with negative dust response at a radius as large as possible: minimize fa(w0)/max|fa| at fixed w0/V. (mu,lambda) random search, 12 cosines. Usage dsearch.py"""
from core import *;import os,json
from multiprocessing import get_context
def bas(v,n=13): return np.array([np.cos(np.pi*k*v) for k in range(1,n)])
def ob(c,N,w0,x):
    v=lin(N);h=c@bas(v);h=h*thr(v,h,1e-9)*x;K,g,fa=grad(v,h,0*v);i=int(round(w0*N));return fa[i]*N/(1/(1-w0)-1),K
def job(a):
    w0,x,sd=a;g=np.random.default_rng(sd);c=g.normal(size=12)*np.exp(-np.arange(12)/6);y,_=ob(c,120,w0,x);s=.3
    for t in range(600):
        d=c+s*np.abs(c).max()*g.normal(size=12)*(g.random(12)<.4);z,_=ob(d,120,w0,x)
        if z<y: y,c=z,d;s*=1.2
        else: s=max(.96*s,.005)
    return dict(w0=w0,x=x,sd=sd,c=list(c),y=y,re=[ob(c,N,w0,x) for N in (400,800)])
if __name__=='__main__':
    F='dsearch.jsonl';dn={(r['w0'],r['x'],r['sd']) for r in map(json.loads,open(F))} if os.path.exists(F) else set();Q=[(w,x,s) for x in (.9,) for w in (.05,.1,.2,.4) for s in range(3)]
    with get_context('fork').Pool(6) as p:
        for r in p.imap_unordered(job,[q for q in Q if q not in dn]): open(F,'a').write(json.dumps(r)+'\n');print(r['w0'],r['x'],r['sd'],r['y'],r['re'],flush=True)
