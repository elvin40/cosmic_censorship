"""As adv.py, but only rays with K > 0.3 max K. Adversarial search: minimize margin=(kap/2-K-T)/(K(K+T)) over data and rays, amplitude = x * threshold. CMA-ES, checkpoint per task, final values on 641 and 1281 rays."""
import sys,json,os,zlib;from core import *;from multiprocessing import Pool
def basis(b,v):
    g=lambda c,w:np.exp(-((v-c)/w)**2)
    if b=='cos': return np.array([np.cos(np.pi*k*v) for k in range(1,11)]).T
    if b=='osc': return np.array([f(np.pi*k*v) for k in (3,6,10,15,20) for f in (np.cos,np.sin)]).T
    if b=='shell': return np.array([g(c,.035) for c in np.linspace(.1,.95,10)]).T
    if b=='log1': return np.array([np.exp(-((np.log(1-v+2e-2)+a)/.6)**2) for a in np.linspace(0,3.9,10)]).T
    if b=='log0': return np.array([np.exp(-((np.log(v+2e-2)+a)/.6)**2) for a in np.linspace(0,3.9,10)]).T
    if b=='step': return np.array([np.tanh((v-c)/.03) for c in np.linspace(.05,.95,10)]).T
    if b=='mix': return np.array([v,v*v,g(.1,.05),g(.3,.05),g(.6,.05),g(.85,.05),np.cos(18*v),np.sin(18*v),np.log(1.02-v),np.log(v+.02)]).T
def low(R,v,all_rays=True):
    m=margin(R);n=len(v);ok=(R[0]>.3*R[0].max())&(np.arange(n)>=n//8)
    if not ok.any(): return 9.,0
    m=np.where(ok,m,9.);j=int(np.argmin(m));return float(m[j]),j
def ev(c,B,v,x,s=None):
    f=B@c;f=f-f[0]
    if np.ptp(f)<1e-9: return 9.,0,0.,None
    f/=np.ptp(f);s=thr(v,f,14) if s is None else s;n,R,pk=run(v,x*s*f)
    if n<len(v): return 9.,0,s,None
    m,j=low(R,v);return m,j,s,R
def cma(fun,d,rng,gens,lam=12):
    mu=lam//2;w=np.log(mu+.5)-np.log(np.arange(1,mu+1));w/=w.sum();me=1/(w@w);cc=4/(d+4);cs=(me+2)/(d+me+5);c1=2/((d+1.3)**2+me);cm=min(1-c1,2*(me-2+1/me)/((d+2)**2+me));ds=1+cs;chi=np.sqrt(d)*(1-1/(4*d))
    m=rng.normal(size=d);s=.5;C=np.eye(d);pc=np.zeros(d);ps=np.zeros(d);best=(9.,m)
    for g in range(gens):
        D,Q=np.linalg.eigh(C);D=np.sqrt(np.maximum(D,1e-16));Z=rng.normal(size=(lam,d));Y=Z*D@Q.T;X=m+s*Y;f=np.array([fun(q) for q in X]);i=np.argsort(f)
        if f[i[0]]<best[0]: best=(f[i[0]],X[i[0]].copy())
        y=w@Y[i[:mu]];m=m+s*y;ps=(1-cs)*ps+np.sqrt(cs*(2-cs)*me)*(Q@((Q.T@y)/D));pc=(1-cc)*pc+np.sqrt(cc*(2-cc)*me)*y
        C=(1-c1-cm)*C+c1*np.outer(pc,pc)+cm*(Y[i[:mu]].T*w)@Y[i[:mu]];s*=np.exp(min(1,cs/ds*(np.linalg.norm(ps)/chi-1)));z=np.linalg.norm(m);m/=z;s/=z
        if s<1e-4: break
    return best
def task(a):
    b,x,r=a;v=np.linspace(0,1,241 if x>.98 else 161);B=basis(b,v);rng=np.random.default_rng(zlib.crc32(repr(a).encode()));f,c=cma(lambda q:ev(q,B,v,x)[0],10,rng,GENS);out=[]
    for N in (641,1281):
        w=np.linspace(0,1,N);Bw=basis(b,w);g=Bw@c;g=(g-g[0]);g/=np.ptp(g);s=thr(w,g,24);n,R,pk=run(w,x*s*g);m,j=low(R,w) if n==N else (np.nan,0);out.append([m,w[j],R[0,j],R[1,j]/2,R[2,j],R[0,-1]])
    return dict(b=b,x=x,r=r,f161=f,fine=out,c=list(map(float,c)))
GENS=int(os.environ.get('GENS',90))
if __name__=='__main__':
    F='adv2.jsonl';done={(d['b'],d['x'],d['r']) for d in map(json.loads,open(F))} if os.path.exists(F) else set()
    T=[(b,x,r) for r in range(2) for x in (.6,.9,.99,.999) for b in ('cos','osc','shell','log1','log0','step','mix')];T=[t for t in T if t not in done]
    with Pool(9) as p:
        for d in p.imap_unordered(task,T):
            open(F,'a').write(json.dumps(d)+'\n');print(d['b'],d['x'],d['r'],'%.4f'%d['f161'],[np.round(q,4).tolist() for q in d['fine']],flush=True)
