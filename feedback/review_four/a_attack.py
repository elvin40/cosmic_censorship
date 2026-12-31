"""Targeted search against (S): DK[Z]>=0, and R>=2T. Objectives (sign decides): o=0: DK[Z]/(2 T K); o=1: (R/(2T)-1)/K. CMA-ES, 14 coefficients, 5 bases incl. perturbations of both echoing profiles and scale-separated data. Refined at two finer grids. Appends to a_attack.csv, skip if done."""
import sys,os;from a_flow import *;from opt import cma;from multiprocessing import get_context
z=np.load('../convex_proof_2/echo.npz');EX,EH=z['x'],z['h']
def grid(b,N): return sinhgrid(1.,N,0.,1e-3,.7) if b in('log0','two') else sinhgrid(1.,N,1.,1e-2,.6) if b=='log1' else lin(1.,N)
def base(b,x):
    if b=='cos': return np.array([np.cos(np.pi*k*x) for k in range(1,15)])
    if b=='log0': return np.array([np.tanh(np.log((x+1e-9)/c)/.4) for c in np.geomspace(2e-4,.95,14)])
    if b=='log1': return np.array([np.exp(-((np.log(1-x+1e-3)-c)/.35)**2) for c in np.linspace(np.log(.004),0,14)])
    if b=='two': return np.array([np.exp(-((x-c)/w)**2) for c,w in ((.02,.006),(.03,.01),(.05,.015),(.08,.02),(.12,.04),(.2,.06),(.3,.08),(.4,.1),(.5,.1),(.6,.1),(.7,.1),(.8,.1),(.9,.08),(.97,.05))])
    t=int(b[4:]);e=CS(EX,EH[t])(np.minimum(x,1.));return np.array([10*e/np.ptp(e)]+[np.cos(np.pi*k*x) for k in range(1,14)])
def ev(c,b,f,N):
    x,vp=grid(b,N);h=c@base(b,x);h=h-h[0];h=h*thr(x,vp,h/abs(h).max(),1e-4 if f<.99 else 1e-8)/abs(h).max()*f;Z,Dk,T,X,k=Zf(x,h);r=run(x,vp,ser(h,Z),False,False)[2];return r[1,-1],Dk,T,r[0,-1]
def ob(c,b,f,N,o):
    try: d,Dk,T,K=ev(c,b,f,N)
    except Exception: return 1e3
    q=d/(2*T*K) if o==0 else ((d+Dk)/(2*T)-1)/K;return q if np.isfinite(q) and K>1e-12 else 1e3
def job(a):
    b,f,o,sd=a;g=np.random.default_rng(sd+17);c=g.normal(size=14)*np.exp(-np.arange(14)/8) if b[:4]!='echo' else np.r_[1,.05*g.normal(size=13)]
    QC=[1e9]
    def G(c):
        q=ob(c,b,f,121,o)
        if q<QC[0]: q=max(q,ob(c,b,f,181,o));QC[0]=min(q,QC[0])
        return q
    c,y=cma(G,c,.3 if b[:4]!='echo' else .05,220,14,sd);return a,y,[(ob(c,b,f,N,0),ob(c,b,f,N,1),*ev(c,b,f,N)[2:]) for N in (241,481,961)]
if __name__=='__main__':
    F='a_attack.csv';done={l.split('|')[0] for l in open(F)} if os.path.exists(F) else set()
    J=[(b,f,o,s) for s in (0,1) for f in (.1,.6,.95,.999) for o in (0,1) for b in ('cos','log0','log1','two','echo0','echo3')];J=[a for a in J if '%s,%g,%d,%d'%a not in done]
    with get_context('spawn').Pool(4) as P,open(F,'a') as fh:
        for a,y,o in P.imap_unordered(job,J): fh.write('%s,%g,%d,%d|%.4g|'%(*a,y)+' ; '.join('S %.4g R %.4g T %.3g K %.3g'%q for q in o)+'\n');fh.flush()
