"""Search over data h for small second variation of K(V;h), V=1 last ray. Objectives (all to be minimized):
 dust: (min over w of dust ratio -1)/K     (infinite frequency limit of Hess K against Hess K2)
 eig : (smallest eigenvalue of Hess K against Hess K2 -1)/K on 32 cubic splines and h
 conc: 1 - dK (Hess K)^-1 dK on the same space
Data bases: cos, logc (scales at the center), logV (scales at the last ray), rough (abs(v-c)^1.05), kink (abs(v-c), only C^0), pulses. (1+lambda) random search with adaptive step. Final data re-evaluated at finer grids with 48 splines.
Usage: hsearch.py tasks_budget nproc"""
from core import *;import os,json,time
from scipy.interpolate import BSpline
from multiprocessing import get_context
def base(b,v):
    if b=='cos': return np.array([np.cos(np.pi*k*v) for k in range(1,15)])
    if b=='logc': return np.array([np.exp(-((np.log(v+1e-3)-c)/.45)**2) for c in np.linspace(np.log(.012),0,12)])
    if b=='logV': return np.array([np.exp(-((np.log(1-v+1e-3)-c)/.45)**2) for c in np.linspace(np.log(.012),0,12)])
    if b=='rough': return np.array([np.abs(v-c)**1.05*(np.sign(v-c) if j%2 else 1) for j,c in enumerate(np.linspace(.04,.97,13))])
    if b=='kink': return np.array([np.abs(v-c) for c in np.linspace(.05,.97,14)])
    if b=='pulses': return np.array([np.exp(-((v-c)/.04)**2) for c in np.linspace(.06,1.,14)])
def gr(b,N): return two(N,.02,.02,.6) if b in('logc','logV') else lin(N)
def spl(v,n):
    x=np.linspace(0,1,len(v));t=np.r_[[0]*3,np.linspace(0,1,n-2),[1]*3];return np.array([BSpline(t,np.eye(n)[i],3)(x) for i in range(n)])
def small(v,h,n,vec=False):
    z=0j*v;B=np.vstack([spl(v,n)[:-1],h/np.abs(h).max()]);G=[grad(v,h+1e-40j*b,z)[1].imag/1e-40 for b in B];G0=[grad(v,1e-40j*b,z)[1].imag/1e-40 for b in B];H=B@np.array(G).T;W=B@np.array(G0).T;H=(H+H.T)/2;W=(W+W.T)/2
    D=1/np.sqrt(np.diag(W));H=H*D[:,None]*D;W=W*D[:,None]*D;w,U=np.linalg.eigh(W);m=w>1e-9*w[-1];T=U[:,m]/np.sqrt(w[m]);l,Q=np.linalg.eigh(T.T@H@T);K,g,_=grad(v,h,0*v);y=T.T@(D*(B@g));c=float(y@np.linalg.solve(T.T@H@T,y));d=(D*(T@Q[:,0]))@B
    return (l[0],c,float(K),d) if vec else (l[0],c,float(K))
DW={}
def dust(v,h,full=False):
    k=(len(v),v[1])
    if k not in DW: DW[k]=grad(v,0*v,0*v)[2]
    K,g,fa=grad(v,h,0*v);q=fa[2:-1]/DW[k][2:-1];i=int(np.argmin(q));return (float(q[i]),float(v[2+i]),float(K))
def ob(t,b,x,c,N,n=16,tol=1e-7):
    v=gr(b,N);h=c@base(b,v);h=h*thr(v,h,tol)*x
    if t=='dust': q,w,K=dust(v,h);return (q-1)/K,q,K,w
    l,e,K=small(v,h,n);return ((l-1)/K if t=='eig' else 1-e),l,K,e
def job(a):
    t,b,x,sd,B=a;g=np.random.default_rng(1000+sd);N=160;m=len(base(b,lin(5)));c=g.normal(size=m)*np.exp(-np.arange(m)/g.uniform(4,30) if b=='cos' else 0);f=lambda c:ob(t,b,x,c,N)[0]
    y=f(c);y0=y;s=.3;T=time.time();n=0
    while time.time()-T<B:
        d=c+s*np.abs(c).max()*g.normal(size=m)*(g.random(m)<.4);z=f(d);n+=1
        if z<y: y,c=z,d;s*=1.25
        else: s=max(.95*s,.004)
        if s<.0045 and n>400: s=.05;                                     # restart of the step size
    return dict(t=t,b=b,x=x,sd=sd,n=n,y0=y0,y=y,c=list(c),re=[ob(t,b,x,c,M,n,1e-10) for M,n in ((320,16),(320,32),(640,48))])
if __name__=='__main__':
    F='hsearch.jsonl';dn=[(r['t'],r['b'],r['x'],r['sd']) for r in map(json.loads,open(F))] if os.path.exists(F) else [];B=float(sys.argv[1]);Q=[(t,b,x,s,B) for s in (0,1) for x in (.9,.99,.5,.999) for t in ('dust','eig','conc') for b in ('cos','logc','logV','rough','kink','pulses')]
    with get_context('fork').Pool(int(sys.argv[2])) as p:
        for r in p.imap_unordered(job,[q for q in Q if q[:4] not in dn]): open(F,'a').write(json.dumps(r)+'\n');print(r['t'],r['b'],r['x'],r['sd'],'n',r['n'],'start %.4g end %.4g'%(r['y0'],r['y']),'re',[tuple(float('%.4g'%q) for q in z) for z in r['re']],flush=True)
