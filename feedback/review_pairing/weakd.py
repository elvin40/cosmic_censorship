"""Weak-field limit: inf over data h (K(1;h)=1e-3) of (dust ratio -1)/K and of (smallest eigenvalue-1)/K. Convexity of K-K2 at quartic order needs >=0. Search over several bases, both quantities; refined."""
from hsearch import *
GR={'fine':lambda N:two(N,.003,.003,1.5)}
def dat(b,c,v):
    if b=='wide': return c@np.vstack([np.exp(-((np.log(v+1e-4)-a)/.5)**2) for a in np.linspace(np.log(.003),0,14)]+[np.exp(-((np.log(1-v+1e-4)-a)/.5)**2) for a in np.linspace(np.log(.003),-.5,12)])
    return c@base(b,v)
def o(t,b,c,N,n=16):
    v=GR['fine'](N) if b=='wide' else gr(b,N);h=dat(b,c,v);z=0*v;h=h/np.ptp(h)*.02
    for _ in range(3): h=h*np.sqrt(1e-3/grad(v,h,z)[0])
    if t=='dust': q,w,K=dust(v,h);return (q-1)/K,w
    l,e,K=small(v,h,n);return (l-1)/K,e
def run(a):
    t,b,sd,B=a;g=np.random.default_rng(sd+5);n=26 if b=='wide' else len(base(b,lin(4)));c=g.normal(size=n);f=lambda c:o(t,b,c,160)[0];y=f(c);y0=y;s=.3;T=time.time();k=0
    while time.time()-T<B:
        d=c+s*np.abs(c).max()*g.normal(size=n)*(g.random(n)<.3);z=f(d);k+=1
        if z<y: y,c=z,d;s*=1.25
        else: s=max(.95*s,.004)
    return dict(t=t,b=b,sd=sd,k=k,y0=y0,y=y,c=list(c),re=[o(t,b,c,N,n) for N,n in ((320,16),(640,16),(640,32))])
if __name__=='__main__':
    F='weakd2.jsonl';Q=[(t,b,s,100.) for s in range(3) for t in ('dust','eig') for b in ('wide','rough','cos','logV')]
    with get_context('fork').Pool(4) as p,open(F,'a') as fh:
        for r in p.imap_unordered(run,Q): fh.write(json.dumps(r)+'\n');fh.flush();print(r['t'],r['b'],r['sd'],'evals',r['k'],'%.4g -> %.4g'%(r['y0'],r['y']),[tuple(float('%.4g'%q) for q in z) for z in r['re']],flush=True)
