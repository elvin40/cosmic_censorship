"""Minimization over data of rho=kappa/(2(e^K-1)), kappa=dK/dlog s on a ray (monotone K needs rho>=0; the stronger claim (E) needs rho>=1).
mode L<K0>: s is chosen so that max_v K=K0 (first time); all arrived rays with K>=0.8 K0 count.
mode A<x>: s=s*(1-10^-x), s*=first threshold of the line; only rays behind the critical ray count (v>=1.03 v_c, K>=0.05).
Grids: two passes, second pass clustered at the critical ray (or at the ray of max K). Ray 0..N/25 near the center are excluded.
Usage: kap.py seeds gens nproc -> kap.csv, kapbest/*.npy (skip-if-done)"""
import os,sys,csv,time,numpy as np
from multiprocessing import get_context
import dn,ev,fold,red
G=ev.G
def fams(b):
    """list of profile functions (linear families) and R; 'free': nonlinear parameters"""
    p=fold.pulse;o=fold.osc
    if b=='osc': return 8.,[p(1,.3)]+[o(c,w,k,q) for c,w,k in ((1.2,.4,8.),(2.,.6,5.),(3.,.6,8.),(4.5,.9,4.),(6.,.6,10.)) for q in (0.,np.pi/2)]
    if b=='shells': return 13.,[p(c,w) for c,w in ((.5,.18),(1,.25),(1.6,.25),(2.4,.3),(3.5,.35),(5.,.4),(7.,.4),(9.5,.5),(11.5,.5))]
    if b=='center': return 3.,[p(c,w) for c,w in ((0,.06),(0,.12),(.1,.05),(0,.25),(.2,.08),(.35,.12),(.55,.2),(.9,.3),(1.4,.4),(2.,.35))]
    if b=='skew': 
        def sk(c,a,d): # phi: steep side a, gentle side d (smooth, even through r^2)
            return lambda r:(lambda f,e:(f(r+e)*(r+e)-f(r-e)*(r-e))/(2*e))(lambda x:x*x/(1+x*x)/(np.exp(-np.clip((x-c)/a,-40,40))+np.exp(np.clip((x-c)/d,-40,40))),1e-5)
        return 6.,[sk(c,a,d) for c in (.8,1.6,2.6,3.6) for a,d in ((.05,.35),(.25,.05))]+[p(.4,.15)]
    if b=='second': return 8.,[fold.fam3(np.eye(3)[i]) for i in range(3)]+[p(c,w) for c,w in ((.5,.18),(1.5,.4),(2.5,.4),(3.5,.5),(5.,.5))]
def build(b,x,v):
    if b=='free': # 5 pulses: amplitude, center, width, wave number
        x=x.reshape(5,4);h=0.
        for i,(a,c,w,k) in enumerate(x):
            c=np.exp(1.2*np.tanh(c)+(-.7,0.,.5,1.,1.5)[i]-.3);w=c*np.exp(np.tanh(w)-1.2);h=h+a*fold.osc(c,w,abs(k)*2/w,0.)(v)
        return h
    f=fams(b)[1];n=np.array([1/np.abs(g(np.linspace(0,fams(b)[0],1500))).max() for g in f]);return sum(a*q*g(v) for a,q,g in zip(x,n,f))
DIM=dict(free=20,osc=11,shells=9,center=10,skew=9,second=8);RR=dict(free=14.,osc=8.,shells=13.,center=3.,skew=6.,second=8.)
def bis(f,lo,hi,tol):
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m in(lo,hi): break
        if f(m): hi=m
        else: lo=m
    return lo,hi
def drun(v,h): o=dn.run(v,h);return o[0],o[1],o[2],o[4]
def rrun(v,h):                                  # author's scheme on the same interface
    o=red.q(v[1:],h[1:]);return o[0],max(o[1]-4,0),np.r_[0.,o[6]],o[4]
def level(v,h,mode,val,run=drun,s0=None):
    A=mode=='A';N=len(v)
    if A: f=lambda s:run(v,s*h)[0]!=0
    else:
        def f(s): o=run(v,s*h);return o[0]!=0 or np.nanmax(o[2][:max(o[1],1)])>=val
    if s0 is None:
        a=.01/np.abs(h).max()
        while not f(a): a*=1.25
        lo=a/1.25;hi=a
    else:
        lo,hi=s0*.995,s0*1.005
        while f(lo): lo*=.98
        while not f(hi): hi*=1.02
    lo,hi=bis(f,lo,hi,1e-10 if not A else 10.**(-val-4));o=run(v,hi*h)
    if A: return lo,v[min(o[1],N-1)]
    k=o[2][:o[1]]
    return hi,(v[int(np.nanargmax(k))] if len(k)>1 else v[-1])
def rho(v,h,s,vc,mode,val,run=drun):
    if mode=='A': s=s*(1-10.**-val);d=10.**(-val-1)
    else: d=1e-5
    a,b=run(v,s*(1-d)*h),run(v,s*(1+d)*h);c=run(v,s*h);n=min(a[1],b[1],c[1]);j0=len(v)//25
    if n<=j0+3: return 1e3,0,0,0
    K=c[2][:n];ka=(b[2][:n]-a[2][:n])/np.log((1+d)/(1-d));ok=np.isfinite(K)&np.isfinite(ka);ok[:j0]=False
    ok&=(K>=.8*val) if mode=='L' else ((v[:n]>=1.03*vc)&(K>=.05))
    if not ok.any(): return 1e3,0,0,0
    with np.errstate(all='ignore'): q=np.where(ok,ka/(2*np.expm1(K)),1e9)
    i=int(np.argmin(q));return float(q[i]),float(v[i]),float(K[i]),float(ka[i])
def evalu(b,x,mode,val,N,run=drun,full=False):
    R=RR[b];v=np.linspace(0,R,N+1);h=build(b,x,v)
    if not np.isfinite(h).all() or np.abs(h).max()<1e-6: return (1e3,0,0,0)
    s,vc=level(v,h,mode,val,run)
    if .02*R<vc<R*.999: v=dn.grid(R,N+1,vc,.03*vc,.5);h=build(b,x,v);s,vc=level(v,h,mode,val,run,s)
    q=rho(v,h,s,vc,mode,val,run)
    return q+(s,vc) if full else q
def cma(f,n,seed,gens):
    g=np.random.default_rng(seed);lam=16;mu=8;w=np.log(mu+.5)-np.log(np.arange(1,mu+1));w/=w.sum();me=1/(w@w);X=[g.normal(size=n)*10**g.uniform(-1.2,0,n) for _ in range(60)];Y=[f(x) for x in X];o=int(np.argmin(Y));m=xb=X[o];best=Y[o]
    sig=.3*np.abs(m).max();C=np.eye(n);ps=pc=np.zeros(n);cs=(me+2)/(n+me+5);ds=1+cs;cc=4/(n+4);c1=2/((n+1.3)**2+me);cm=min(1-c1,2*(me-2+1/me)/((n+2)**2+me));ch=n**.5*(1-1/(4*n))
    for k in range(gens):
        D,B=np.linalg.eigh(C);D=np.sqrt(np.maximum(D,1e-14));z=g.normal(size=(lam,n));Y=(z*D)@B.T;P=m+sig*Y;F=np.array([f(p) for p in P]);o=np.argsort(F)
        if F[o[0]]<best: best,xb=F[o[0]],P[o[0]]
        y=w@Y[o[:mu]];m=m+sig*y;ps=(1-cs)*ps+np.sqrt(cs*(2-cs)*me)*(B@((B.T@y)/D));hs=np.linalg.norm(ps)<1.6*ch;pc=(1-cc)*pc+hs*np.sqrt(cc*(2-cc)*me)*y
        C=(1-c1-cm)*C+c1*np.outer(pc,pc)+cm*(Y[o[:mu]].T*w)@Y[o[:mu]];sig*=np.exp(cs/ds*(np.linalg.norm(ps)/ch-1))
    return best,xb
def job(z):
    b,mode,val,sd,gens=z;t=time.time()
    try:
        y,x=cma(lambda a:evalu(b,a,mode,val,400)[0],DIM[b],sd,gens);np.save(f'kapbest/{b}_{mode}{val}_{sd}.npy',x);out=[b,mode,val,sd,'%.4f'%y]
        for r,nm,N in ((drun,'dn',800),(drun,'dn',1600),(drun,'dn',3200),(rrun,'red',1600),(rrun,'red',3200)):
            q=evalu(b,x,mode,val,N,r,True);out.append('%s%d: %.4f v=%.4f K=%.3f kap=%.4g s=%.6f vc=%.4f'%((nm,N)+tuple(q[:4])+tuple(q[4:] if len(q)>4 else (0,0))))
        return out+['%.0fs'%(time.time()-t)]
    except Exception as e: import traceback; return [b,mode,val,sd,'ERROR '+traceback.format_exc()[-300:]]
if __name__=='__main__':
    os.makedirs('kapbest',exist_ok=True);F='kap.csv';done={tuple(l[:4]) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    J=[(b,m,x,sd,int(sys.argv[2])) for sd in range(int(sys.argv[1])) for m,x in (('L',1.5),('L',3.),('A',2),('A',4)) for b in DIM];J=[z for z in J if tuple(map(str,z[:4])) not in done]
    with get_context('fork').Pool(int(sys.argv[3])) as p,open(F,'a',newline='') as fh:
        for o in p.imap_unordered(job,J): csv.writer(fh).writerow(o);fh.flush();print(o,flush=True)
