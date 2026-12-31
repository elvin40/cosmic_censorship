"""Dust response of K(V) when the background contains dust too (data = smooth part + oscillation of very short wavelength with envelope sqrt(2f)). Minimize (ratio-1)/K, or ratio at K>=floor. Support of dust inside v<.9."""
from hsearch import *
def thr2(v,h,f,tol=1e-8):
    F=lambda s:not(np.isfinite(grad(v,s*h,s*s*f)[0]) and grad(v,s*h,s*s*f)[0]<8);hi=.05
    while not F(hi): hi*=1.15
    lo=hi/1.15
    while hi-lo>tol*hi: m=(lo+hi)/2;lo,hi=(lo,m) if F(m) else (m,hi)
    return lo
def dat(c,v): B=np.array([np.exp(-((v-a)/.05)**2) for a in np.linspace(.05,.85,12)]);return c[:14]@base('cos',v),(c[14:]**2)@B*np.clip((.95-v)/.05,0,1)
def ob2(c,N,x,fl):
    v=lin(N);h,f=dat(c,v);s=thr2(v,h,f)*x;h=s*h;f=s*s*f;K,g,fa=grad(v,h,f);f0=grad(v,0*v,0*v)[2];q=fa[3:-2]/f0[3:-2];i=int(np.argmin(q));return ((q[i]-1)/K if fl==0 else q[i]+100*max(0,fl-K)),float(q[i]),float(K),float(v[3+i])
def job2(a):
    sd,x,fl,B=a;g=np.random.default_rng(sd);c=g.normal(size=26)*np.r_[np.full(14,g.choice([.02,.3,1])),np.full(12,1.)];f=lambda c:ob2(c,120,x,fl)[0];y=f(c);y0=y;s=.3;T=time.time();n=0
    while time.time()-T<B:
        d=c+s*np.abs(c).max()*g.normal(size=26)*(g.random(26)<.3);z=f(d);n+=1
        if z<y: y,c=z,d;s*=1.25
        else: s=max(.95*s,.005)
    return dict(sd=sd,x=x,fl=fl,n=n,y0=y0,y=y,c=list(c),re=[ob2(c,N,x,fl) for N in (240,480,960)])
if __name__=='__main__':
    F='dust2.jsonl';Q=[(s,x,fl,120.) for x in (.9,.5,.99) for fl in (0,.3) for s in range(3)]
    with get_context('fork').Pool(3) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job2,Q): fh.write(json.dumps(r)+'\n');fh.flush();print(r['sd'],r['x'],r['fl'],'n',r['n'],'%.4g -> %.4g'%(r['y0'],r['y']),[tuple(float('%.4g'%q) for q in z) for z in r['re']],flush=True)
