"""Alternating periodic interiors from random center functions. For each: cone data, nakedness of the smooth exterior (referee's ray code, two settings),
period means of a1 in four forms, measured growth exponent of a smooth interior perturbation. Results in ensemble.csv (resumes)."""
import sys,os,csv; from per import *; sys.path[:0]=['../inequality','../review_smooth_naked']; from sim import Grid,EPS; from scipy.interpolate import CubicSpline; import core
PQ=((0,3.5),(1,3.5),(2,3.5),(1,5.))
def seeds(seed):
    r=np.random.default_rng(seed); P=P0*[.5,1,2][seed%3]; co=r.normal(size=(3,2))*np.array([1,.5,.25])[:,None]; amp=[.35,.7,1.0,1.3][(seed//3)%4]; return P,center(P,240,co*amp/np.sqrt((co**2).sum())*[.6,1,1.3][seed%3]),0.
def naked(C,P):
    nk=[]
    for m,dt in ((96,.01),(160,.006)):
        t=np.arange(m)*P/m; ze=np.interp(t,np.r_[C['t']-P,C['t'],C['t']+P]-C['t'][0],np.r_[C['ze'],C['ze'],C['ze']])
        try: nk.append(core.rays(core.series(ze,P,10),dt=dt)[0])
        except core.Bad: nk.append('bad')
    return nk
def rate(S,a,alt=True,tmax=70.):
    """largest rate per t of the linear flow in bounded delta w, on the exactly periodic background (reset after every step H)"""
    P=S['P']; H=P/2 if alt else P; tm=min(7./a,tmax); G=Grid(tm+18,.04); s=slice_(S,0,1e-100); h=CubicSpline(s['xi'],s['h'])(np.minimum(G.xi,s['xi'][-1])); xi=G.xi; eta=G.cum(np.where((xi>.2)&(xi<2.2),np.exp(-1/np.maximum(1e-9,(xi-.2)*(2.2-xi))),0)); nt=int(tm/H); W=[]; sg=1; w0=G.D@eta; err=0
    for k in range(nt):
        o=G.run(sg*h+1j*EPS*eta,H,dt=H/int(np.ceil(H/(.5*G.d))),store=10**9)[-1][2]
        if alt: sg=-sg
        d=(o.real-sg*h)[:200]; err=max(err,np.ptp(d)/np.ptp(h)); eta=o.imag/EPS; W.append(np.sqrt(np.mean((G.D@eta)[:75]**2)))
    l=np.log(np.array(W)); k=max(2,nt//3); return (l[-1]-l[-1-k])/(k*H),(l[-1-k]-l[-1-2*k])/(k*H) if len(l)>2*k else np.nan,err
def crit(S,alt=True,ns=12):
    n=S['n']; N=n//2 if alt else n; q=[]; 
    for i in range(0,N,N//ns):
        s=slice_(S,i,1e-100); f=fields(s); h,v,Sg=s['h'],f['v'],f['S']; r=[qform(s,h,Sg)/qform(s,h,h)]
        for p,z in PQ: g=lambda x,y:wform(s,x,y,p,z); b=g(h,v)/g(v,v); r.append((g(h,Sg)-b*g(v,Sg))/(g(h,h)-b*g(h,v)))
        q.append(r)
    q=np.array(q); return q.mean(0),q.min(0)
KEYS=['seed','P','A0','m','thmax','mumax','naked1','naked2']+['Q']+['m%g_%g'%k for k in PQ]+['minQ']+['min%g_%g'%k for k in PQ]+['lam','lam_prev','lam_over_2a','err','stat']
def one(seed,data=seeds,alt=True,dorate=True):
    P,c0,dr=data(seed); S=march(c0,P,L=12.,dr=dr)
    if S is None: return dict(seed=seed,P=P,stat='no interior')
    a=cone(S)['a'].mean(); S=march(c0,P,L=min(9/a+10,250.),dr=dr); C=cone(S); nk=naked(C,P); av,mi=crit(S,alt); l=rate(S,a,alt) if dorate else (np.nan,)*3
    return dict(zip(KEYS,[seed,P,a,-C['ze'].mean(),abs(C['th']).max(),(1-S['gb']/S['g']).max(),*nk,*av,*mi,l[0],l[1],l[0]/2/a,l[2],'ok']))
def safe(s):
    try: return one(s)
    except Exception as e: return dict(seed=s,stat=repr(e)[:80])
if __name__=='__main__':
    from multiprocessing import Pool
    done=set()
    if os.path.exists('ensemble.csv'): done={int(r['seed']) for r in csv.DictReader(open('ensemble.csv'))}
    new=not done; f=open('ensemble.csv','a',newline=''); w=csv.DictWriter(f,KEYS); new and w.writeheader()
    with Pool(8) as p:
        for r in p.imap_unordered(safe,[s for s in range(int(sys.argv[1])) if s not in done]): w.writerow(r); f.flush(); print({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()},flush=True)
