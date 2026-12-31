"""Dedicated search for a nonconvex dispersing set. Mode near: minimize [p(h+eps d)+p(h-eps d)-2p(h)]/(eps^2 K2(d)) over h and d, h threshold datum, p=1/threshold factor. Mode far: minimize (s*((a+b)/2)-1)/K2((a-b)/2), a, b threshold data. Must stay >=0.
Bases: 14 functions, or echoing profile + 13 cosines. Re-evaluated at 2x and 4x."""
from mid import *;import time
def hh(b,c,v):
    if b[:4]=='echo': z=Z2 if b[4]=='2' else Z1;k=int(b[6:]);return CS(z['x'],z['h'][k])(v)+c[:14]@HS.base('cos',v)*.3
    return c@HS.base(b,v)
def ob(a,c,N,tol):
    m,b=a;v=two(N,1.,.01,.7) if b[:4] in('echo','logV') else lin(N);n=len(c)//2;h=hh(b,c[:n],v);d=c[n:]@HS.base('cos' if b[:4]=='echo' else b,v);W=lambda d:allK(v,1e-3/np.ptp(d)*d)[2][-1]/(1e-3/np.ptp(d))**2
    if m=='near': h=h*thr(v,h,tol);d=d/np.ptp(d)*np.ptp(h);e=.003 if tol>1e-11 else .001;return ((1/thr(v,h+e*d,tol,1.)+1/thr(v,h-e*d,tol,1.))-2)/e**2/W(d)
    h=h*thr(v,h,tol);d=hh(b,c[n:],v);d=d*thr(v,d,tol)*(1 if b[:4]!='echo' else -1);return (thr(v,(h+d)/2,tol)-1)/W((h-d)/2)
def run(a):
    m,b,sd,B=a;g=np.random.default_rng(sd+77);n=len(HS.base('cos' if b[:4]=='echo' else b,lin(4)));z=.1 if b[:4]=='echo' else 1;c=np.r_[g.normal(size=n)*z*np.exp(-np.arange(n)/20),g.normal(size=n)*(z if m=='far' else 1)];f=lambda c:ob((m,b),c,150,1e-10);y=f(c);y0=y;s=.3;T=time.time();k=0
    while time.time()-T<B:
        q=np.r_[np.full(n,np.abs(c[:n]).max()),np.full(n,np.abs(c[n:]).max())];d=c+s*q*g.normal(size=2*n)*(g.random(2*n)<.3);z=f(d);k+=1
        if z<y: y,c=z,d;s*=1.25
        else: s=max(.95*s,.003)
    return dict(m=m,b=b,sd=sd,k=k,y0=y0,y=y,c=list(c),re=[ob((m,b),c,N,1e-13) for N in (300,600)])
if __name__=='__main__':
    F='csearch.jsonl';dn={(r['m'],r['b'],r['sd']) for r in map(json.loads,open(F))} if os.path.exists(F) else set();Q=[(m,b,s,150.) for s in range(3) for b in ('echo2_40','cos','logV','rough','echo1_30','echo2_150','logc','pulses') for m in ('near','far')]
    with get_context('fork').Pool(4) as p,open(F,'a') as fh:
        for r in p.imap_unordered(run,[q for q in Q if q[:3] not in dn]): fh.write(json.dumps(r)+'\n');fh.flush();print(r['m'],r['b'],r['sd'],'evals',r['k'],'%.4g -> %.4g'%(r['y0'],r['y']),'2x,4x',r['re'],flush=True)
