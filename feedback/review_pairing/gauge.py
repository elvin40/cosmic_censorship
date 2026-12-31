"""Convexity of the dispersing set at threshold data: p(h)=1/(threshold factor of h) must be convex. Second difference of p at a threshold datum h along d, divided by eps^2 and by K2(d) of the last ray.
Data: both echoing solutions at random phases (exact profiles inside the past cone, critical ray = last ray), and data late in a critical evolution, random families. Directions: random smooth, packets, scales at V. -> gauge.jsonl"""
from mid import *
def job(a):
    sd,N=a;g=np.random.default_rng(50000+sd);fam=('echo2','echo1','echo2','late','brown','logV')[sd%6];v=two(N,1.,.003,1.) if fam!='late' else lin(N)
    try:
        if fam in('echo1','echo2'): z=Z2 if fam=='echo2' else Z1;k=g.integers(len(z['h']));h=CS(z['x'],z['h'][k])(v)
        else: h=rnd(np.random.default_rng(sd),v,fam)
        s=thr(v,h,1e-14);h=h*s;d=rnd(np.random.default_rng(sd+1),v,g.choice(['cos','pulses','osc','logc','logV','rough']));d=d/np.ptp(d)*np.ptp(h);t=1e-3/np.ptp(d);w=allK(v,t*d)[2][-1]/t**2;o=[]
        for e in (.1,.03,.01,1e-3,1e-4): p=[1/thr(v,h+q*e*d,1e-14,1.) for q in (1,-1)];o.append((e,(p[0]+p[1]-2)/e**2/w,p[0]-1,p[1]-1))
        return dict(sd=sd,N=N,fam=fam,s=s,w=w,o=o)
    except Exception as e: return dict(sd=sd,N=N,err=str(e)[:80])
if __name__=='__main__':
    n,m=map(int,sys.argv[1:3]);F='gauge.jsonl';dn={(r['sd'],r['N']) for r in map(json.loads,open(F)) if 'err' not in r} if os.path.exists(F) else set()
    with get_context('fork').Pool(m) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,[(s,N) for N in (300,600) for s in range(n) if (s,N) not in dn]): fh.write(json.dumps(r)+'\n');fh.flush()
