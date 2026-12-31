"""Optimizer in the class of LOCALV.md: slow core x*r^2/(r^2+eps^2)*A^2/(r^2+A^2) over many e-folds plus two late pulses of free sign. Lines through zero, amplitude = fraction of threshold. Objective: strong form at ARRIVAL only (rays with K>1e-5)."""
import sys,json,os,zlib;from lab import *;from scipy.special import erf;import adv
sg=lambda t:1/(1+np.exp(-t))
def par(z):
    al=10+110*sg(z[0]);c1=np.exp(-6*sg(z[1]));A=c1*np.exp(-1-6*sg(z[2]));c2=np.exp(-3*sg(z[3]));return dict(eps=A*np.exp(-al),A=A,p=[(c1*.98,.12+.6*sg(z[4]),z[5]*1.5),(c2*.98,.12+.6*sg(z[6]),z[7]*.8)])
def h(v,q):
    e,A=q['eps'],q['A'];a=v*v/(v*v+e*e)*A*A/(v*v+A*A);sl=.5*A*A/(A*A-e*e)*(np.log1p((v/e)**2)-np.log1p((v/A)**2));y=a+sl
    for c,s,B in q['p']: l=np.log(np.maximum(v,1e-300)/c)/s;y=y+B*(s*np.sqrt(np.pi)/2*(1+erf(l))+np.exp(-l*l))
    return y
def gr(N,q,x): return grid(N,q['eps'],[(c,.5*c*s) for c,s,B in q['p']]+[(q['A'],q['A'])],1e-4 if x<.98 else 1e-5,f=.6)
def ev(q,x,N,it):
    v=gr(N,q,x);f=h(v,q);s=thr(v,f,it);n,R,pk,J,L=run(v,x*s*f);return (None if n<len(v) else (J,L[-1],pk,R[0].max(),R,s,v))
def task(a):
    x,st=a;rng=np.random.default_rng(zlib.crc32(repr(a).encode()))
    def arr(r):
        K,k,T=r[4];q=(K>1e-5)&(np.arange(len(K))>20);a=np.where(q,(k-np.expm1(K)-T)/np.where(q,K*np.expm1(K),1),9.);j=int(a.argmin());g=np.where(q,(k-K-T)/np.where(q,K*(K+T),1),9.);return float(a[j]),float(g.min()),float(r[6][j]),float(K[j])
    def fun(z):
        r=ev(par(z),x,361,14);return 9. if r is None else arr(r)[0]
    z0=np.array([[0,1.5,-.5,-2.,-1.,-1.,0.,0.],[1.,0.,.5,-1.,0.,-.5,0.,-.5]][st%2]);w=lambda y:z0+y*2.;f,y=adv.cma(lambda y:fun(w(y)),8,rng,40,lam=10);q=par(w(y));o=[]
    for N in (801,1601,3201):
        r=ev(q,x,N,24);o.append(None if r is None else [float(t) for t in (*arr(r),r[1],r[2],r[3])])
    return dict(x=x,st=st,f=float(f),q=q,fine=o)
if __name__=='__main__':
    import multiprocessing as mp;F='advslow2.jsonl';done={(d['x'],d['st']) for d in map(json.loads,open(F))} if os.path.exists(F) else set()
    T=[t for t in ((x,st) for st in range(3) for x in (.3,.9,.99,.999)) if t not in done]
    with mp.get_context('fork').Pool(8) as p:
        for d in p.imap_unordered(task,T): open(F,'a').write(json.dumps(d)+'\n');print(d['x'],d['st'],'%.4f'%d['f'],[None if q is None else ['%.4g'%t for t in q] for q in d['fine']],json.dumps(d['q'],default=float),flush=True)
