"""Convexity of K(V,V) in other data variables, and comparisons under rearrangement. V=1, dispersing data."""
from flds import *;from multiprocessing import get_context
def inth(p,v): return np.r_[0,np.cumsum((p[1:]+p[:-1])/2*np.diff(v))]
def Kv(v,h): q=dn.run(v,h);return q[2][-1] if q[0]==0 else np.nan
def fromtheta(t,v): return t+np.r_[0,np.cumsum((t[1:]/v[1:]+np.r_[t[1]/v[1],t[1:-1]/v[1:-1]])/2*np.diff(v))]   # h=theta+int theta/r
def job(a):
    sd,N=a;g=np.random.default_rng(sd);v=np.linspace(0,1,N);n=[];o={}
    P=[abs(rnd(g)(v))+1e-3 for _ in '12'];x=g.choice([.2,.6,.9,.98],2);P=[p*thr(v0,np.interp(v0,v,inth(p,v)),1e-6)*y for p,y in zip(P,x)];K=lambda p:Kv(v,inth(p,v));k=[K(p) for p in P]
    rel=lambda m:(k[0]+k[1]-2*m)/(abs(k[0]-m)+abs(k[1]-m)+1e-12)
    o['increasing data: slope h\' (sum)']=rel(K((P[0]+P[1])/2));o['flux h\'^2']=rel(K(np.sqrt((P[0]**2+P[1]**2)/2)));o['log h\'']=rel(K(np.sqrt(P[0]*P[1])));m=K(np.sqrt(P[0]*P[1]));o['log K in log h\'']=np.log(k[0]*k[1]/m**2)
    f=rnd(g)(v);d=np.gradient(f,v);f=f*thr(v0,np.interp(v0,v,f),1e-6)*.9;d=np.gradient(f,v);a=Kv(v,f)
    T=[p*np.minimum(v/.05,1) for p in P];s=[thr(v0,np.interp(v0,v,fromtheta(t,v)),1e-6)*y for t,y in zip(T,x)];T=[t*z for t,z in zip(T,s)];k=[Kv(v,fromtheta(t,v)) for t in T];o['theta^2 (theta>=0)']=rel(Kv(v,fromtheta(np.sqrt((T[0]**2+T[1]**2)/2),v)));o['theta (theta>=0)']=rel(Kv(v,fromtheta((T[0]+T[1])/2,v)))
    kk=lambda h:(lambda z:np.inf if z!=z else z)(Kv(v,h));o['K(int abs h\')-K(h), rel']=min(kk(inth(abs(d),v))/a-1,9);o['K(increasing rearrangement)-K(h), rel']=min(kk(np.sort(f))/a-1,9);o['K(decreasing rearrangement)-K(h), rel']=min(kk(np.sort(f)[::-1])/a-1,9);return o
if __name__=='__main__':
    with get_context('fork').Pool(4) as p:
        for N in (321,641):
            r=p.map(job,[(s,N) for s in range(160)])
            for k in r[0]: w=np.array([q[k] for q in r]);w=w[np.isfinite(w)];print(N,'%-42s min %.3f max %.3f, negative %d, positive %d of %d'%(k,w.min(),w.max(),(w<-1e-6).sum(),(w>1e-6).sum(),len(w)),flush=True)
