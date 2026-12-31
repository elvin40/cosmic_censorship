"""Search by evolution for an attracting (N=0) limit: random smooth data above threshold, evolved with ../refcode/ref.py to the first singular point O of the center, grid clustered at its cone label V.
Output per datum: V, slope e of K_c against -log(V-y) (K=1/3 state: e=1/2; naked echoing 1,2,3: 0.63, 1.95, 3.30), its scatter, nearest trapped sphere.
census.py n0 n1 -> census.jsonl (resumable)"""
import sys,os,json,time; sys.path.insert(0,'../refcode')
from ref import *
def data(k):
    r=np.random.default_rng(k); m=int(r.integers(1,8)); a=r.normal(size=m); c=r.uniform(0,3.5,m); w=np.exp(r.uniform(np.log(.2),np.log(1.2),m)); q=r.uniform(0,5,m); p=r.uniform(0,6.3,m)
    G=lambda v,i:np.exp(-((v-c[i])/w[i])**2)*np.cos(q[i]*(v-c[i])+p[i])+np.exp(-((v+c[i])/w[i])**2)*np.cos(q[i]*(-v-c[i])+p[i]); return lambda v:sum(a[i]*G(v,i) for i in range(m)),(float(np.exp(r.uniform(np.log(1.02),np.log(30)))) if k<200000 else 1+10**-float(r.uniform(1,5)))    # k>=200000: close to threshold
def regular(f,s,R,N=401):
    v,vp=lin(R,N); A,E,C,T,last,n=go(v,vp,s*f(v)); return last>=N-1 and n==N
def thr(f,R,nb=12):
    lo,hi=1e-3,1e-3
    while regular(f,hi,R) and hi<1e3: lo=hi; hi*=1.6
    for _ in range(nb):
        m=(lo*hi)**.5
        if regular(f,m,R): lo=m
        else: hi=m
    return hi
def fitV(v,vp,h):
    A,E,C,T,last,n=go(v,vp,h); K=Klog(E,vp[::2])[0]; j=max(last//2-3,6); return v[max(last,0)],v[min(n,len(v)-1)],v[::2][:j],K[:j],C[:j]
def analyse(f,s,R,N,V=None,eps0=.05):
    h=lambda v:s*f(v)
    while V is None:                                      # very strong data overflow on the first cone: shorten the domain (causally exact)
        v,vp=lin(R,N); a,b,*_=fitV(v,vp,h(v)); V=b if a>0 else None; R=R if a>0 else R/2
    w=None
    for eps in (.05,1e-2,2e-3,5e-4,2e-4):
        v,vp=clus(min(R,V+3*V+.5),N,V,eps*V,.8); a,b,y,K,C=fitV(v,vp,h(v)); w=(b-a)/V
        ok=np.isfinite(K); y,K=y[ok],K[ok]; V=(a+b)/2
    # refine V: 1/K' is linear in V-y; least squares on the last decade that is resolved
    d=V-y; m=(d>6*w*V)&(d<.15*V)
    if m.sum()<12: return None
    from scipy.optimize import minimize_scalar
    def cost(x): L=-np.log(x-y[m]); p=np.polyfit(L,K[m],1,w=np.gradient(L)**.5); return np.sqrt(np.average((np.polyval(p,L)-K[m])**2,weights=np.gradient(L))),p
    o=minimize_scalar(lambda x:cost(x)[0],bounds=(max(a,y[m][-1]*(1+1e-12)),b+3*(b-a)),method='bounded',options=dict(xatol=1e-12)); V=o.x; r,p=cost(V); L=-np.log(V-y[m]); n=len(L)
    q=np.linspace(L[0],L[-1],7); sl=[float(np.polyfit(L[(L>=q[i])&(L<=q[i+2])],K[m][(L>=q[i])&(L<=q[i+2])],1)[0]) if ((L>=q[i])&(L<=q[i+2])).sum()>3 else None for i in range(5)]
    A,E,C,T,last,n=go(v,vp,h(v),trap=True); tr=(float(v[int(T[0])]),float(v[int(T[1])])) if np.isfinite(T[0]) else None
    return dict(V=float(V),w=float(w),e=float(p[0]),res=float(r),range=float(L[-1]-L[0]),sl=sl,Kmax=float(K[m][-1]),trap=tr,mu=float(np.nanmax(C[:,4])))
def job(k,N=1201):
    f,x=data(k); R=6.; t=time.time(); s0=thr(f,R,12 if k<200000 else 40); o=dict(k=k,s0=s0,x=x)
    for M in (N,2*N-1): o['N%d'%M]=analyse(f,x*s0,R,M)
    o['t']=time.time()-t; return o
if __name__=='__main__':
    fn='census.jsonl'; done={o['k'] for o in map(json.loads,open(fn)) if o.get('N1201') and o.get('N2401')} if os.path.exists(fn) else set()
    for k in range(int(sys.argv[1]),int(sys.argv[2])):
        if k in done: continue
        try: o=job(k)
        except Exception as e: o=dict(k=k,err=repr(e)[:150])
        open(fn,'a').write(json.dumps(o)+'\n')
