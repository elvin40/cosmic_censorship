"""Targeted search minimizing kappa/(2(e^K-1)) at intermediate cones: near a double threshold, near the second and third echoing solutions, and general. The weak limit is 1, so the objective is min over labels with K(y,v)>=K0 of the ratio. Also reports min (ratio-1)/K. c_E.csv"""
import sys,os;from s4 import *;from opt import cma;from multiprocessing import get_context;from scipy.interpolate import CubicSpline as CS
Z={'e2':np.load('../convex_proof_2/echo.npz'),'e3':np.load('echo3.npz')}
def grid(b,N): return lin(1.,N) if b!='two' else lin(3.,N)
def fun(b,c,x):
    g=lambda a,w:np.exp(-((x-a)/w)**2)
    if b[:2] in('e2','e3'):
        z=Z[b[:2]];e=CS(z['x'],z['h'][int(b[2])])(np.minimum(x/.6,1.))+0*x;C=CS(z['x'],z['h'][int(b[2])]);y=x/.6;e=np.where(y<=1,C(np.minimum(y,1.)),float(C(1.))+float(C(1.,1))*(y-1)*np.exp(-2*(y-1)**2));e=e/np.ptp(e)
        return e+sum(a*np.cos(np.pi*k*x) for k,a in enumerate(c[:6],1))*.3+sum(a*g(q,.07) for a,q in zip(c[6:],(.65,.75,.85,.95)))*.5
    if b=='two': return sum(a*g(q,w) for a,(q,w) in zip(c,((.3,.1),(.45,.12),(.6,.15),(1.,.2),(1.4,.2),(1.8,.2),(2.1,.2),(2.4,.2),(2.6,.15),(2.85,.12))))
    return sum(a*np.cos(np.pi*k*x) for k,a in enumerate(c,1))
def val(c,b,f,K0,N,full=0):
    v,vp=grid(b,N);h=fun(b,c,v);h=h-h[0];h=h/abs(h).max();h=h*thr(v,vp,h,1e-3 if f<.9 else 1e-4 if f<.995 else 1e-7)*f;KK,SS,Kc,q=run(v,vp,ser(h,h))
    if q!=-1: return 1e3
    i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=(j>=i+max(3,N//40))&(j>=N//20)&(KK[:,0]>=K0)
    if not g.any(): return 1e3
    r=np.where(g,KK[:,1]/(2*np.expm1(KK[:,0])),1e3);k=np.unravel_index(r.argmin(),r.shape);return (float(r[k]),float(v[2*k[0]]),float(v[k[1]]),float(KK[k[0],0,k[1]]),float(np.nanmax(Kc[0]))) if full else float(r[k])
def job(a):
    b,f,K0,sd=a;QC=1e9;g=np.random.default_rng(sd)
    def F(c):
        nonlocal QC
        try:
            q=val(c,b,f,K0,121)
            if q<QC: q=max(q,val(c,b,f,K0,201));QC=min(QC,q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c,y=cma(F,g.normal(size=10)*(.05 if b[0]=='e' else 1),.05 if b[0]=='e' else .4,200,12,sd);o=[]
    for N in (201,401,801):
        r=val(c,b,f,K0,N,1);o.append(r if isinstance(r,tuple) else (np.nan,)*5)
    return a,y,o
if __name__=='__main__':
    P='c_E.csv';done={l.split('|')[0] for l in open(P)} if os.path.exists(P) else set();J=[(b,f,K0,s) for s in (0,1) for f in (.9,.999) for K0 in (.02,.3) for b in ('two','e20','e24','e30','e36','cos')];J=[a for a in J if '%s,%g,%g,%d'%a not in done]
    with get_context('spawn').Pool(5) as p,open(P,'a') as fh:
        for a,y,o in p.imap_unordered(job,J): fh.write('%s,%g,%g,%d|%.4g|'%(*a,y)+' ; '.join('%.4f @(%.3g,%.3g) K %.3g Kmax %.3g'%q for q in o)+'\n');fh.flush()
