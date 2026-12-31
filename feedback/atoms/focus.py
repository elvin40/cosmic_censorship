"""Hard tests of the final candidates. near: both data within 1e-2..1e-5 of threshold, grid clustered at the critical ray of the first datum. log: data slowly varying in log r (many scales) plus outer pulses (the class that refutes K at fixed labels).
Prints worst: -min D/max|D| and local relative violation, after removing labels where |D| is at rounding level. focus.py near|log n N nproc -> appended to focus.jsonl"""
from flds import *;import sys,json,os
from multiprocessing import get_context
def Q(B,v):
    r,K,om=B['r'],B['K'],B['om'];y=v[:,None];Kc=np.diag(K);M=r*(1-om);w=np.nan_to_num(-np.expm1(-K));S=np.zeros_like(r);S[:,1:]=np.cumsum((w[:,1:]+w[:,:-1])/2*np.diff(v),axis=1);r=np.where(K<10,r,np.nan);S=np.where(K<10,S,np.nan);M=np.where(K<10,M,np.nan);K=np.where(K<10,K,np.nan);Kc=np.where(Kc<10,Kc,np.nan)
    with np.errstate(all='ignore'):
        sm=np.maximum.accumulate(np.maximum.accumulate(np.nan_to_num(1-om,nan=-1),0),1);sm=np.where(np.isfinite(r),sm,np.nan)
        return {'-r':-r,'(v-y-r)^.5':np.sqrt(np.maximum(S,0)),'(v-r)^.5':np.sqrt(np.maximum(S+y,0)),'-log(r-M)':-np.log(r*om),'-(r^2-M^2)^.5':-np.sqrt(np.maximum(r*r-M*M,0)),'-r+2M ^.5':-np.sqrt(np.maximum(r*(1-2*(1-om)),0)),'K':K,'-lam':-np.exp(-K),'log((v-y)/r)':-np.log1p(-S/(v-y)),'(1-lam)^.5':np.sqrt(np.maximum(-np.expm1(-K),0)),'K-log om':K-np.log(om),'K+L':K+B['L'],'Kc':Kc,'(1-lamc)^.5':np.sqrt(np.maximum(-np.expm1(-Kc),0)),'Kc^.5':np.sqrt(np.maximum(Kc,0)),'(1-lamc^1.5)^.5':np.sqrt(np.maximum(-np.expm1(-1.5*Kc),0)),'(1-lamc^2)^.5':np.sqrt(np.maximum(-np.expm1(-2*Kc),0)),'sup mu (quasi)':sm}
def mk(m,sd,N):
    g=np.random.default_rng(4000+sd)
    if m=='near':
        X=[1e-2,1e-3,1e-4,1e-5];f=[rnd(g),rnd(g)];s=[thr(v0,q(v0),1e-6) for q in f];c=v0[min(dn.run(v0,1.002*s[0]*f[0](v0))[1],320)];v=dn.grid(1.,N,c,1e-2,.5);s=[thr(v,q(v),1e-8)*(1-g.choice(X)) for q in f];h=[s[0]*f[0](v),s[1]*f[1](v)*g.choice([-1,1])]
        if sd%2: h[1]=h[0]*(1-g.choice([.1,.01]))+g.choice([-1,1])*1e-2*h[1]*(1 if g.random()<.5 else .1)
    else:
        d=10**g.uniform(-8,-3);v=np.r_[0,np.geomspace(d/30,1,N)];h=[]
        for _ in '12':
            e=d*10**g.uniform(0,1.);rho=10**g.uniform(-3,-1.5);x=g.uniform(.1,.35)*g.choice([-1,1]);p=.5*np.log((v*v+e*e)/(v*v+rho*rho));q=v*v*(1/(v*v+e*e)-1/(v*v+rho*rho));c=g.uniform(.3,.85);o=G(v,c,g.uniform(.05,.15));o*=g.uniform(.02,.3)*thr(v,o,1e-3)*g.choice([-1,1]);h.append(x*(p+q)+o)
        if sd%2: h[1]=h[0]+.05*h[1]
    return v,h
def job(a):
    m,sd,N=a;v,h=mk(m,sd,N);A=[base(v,q) for q in (h[0],h[1],(h[0]+h[1])/2)]
    if A[0] is None or A[1] is None: return dict(m=m,sd=sd,N=N,skip=1)
    if A[2] is None: return dict(m=m,sd=sd,N=N,collapse=1)
    q=[Q(b,v) for b in A];o={};n=len(v)
    for k in q[0]:
        a,b,c=[z[k] for z in q];D=a+b-2*c
        if 'quasi' in k: z=c-np.maximum(a,b);o[k]=(float(np.nanmax(z)),0,0,0);continue
        w=abs(a-c)+abs(b-c);ok=np.isfinite(D)&(w>1e-6*np.nanmax(w))&(abs(D)>1e-9*np.nanmax(abs(D)))
        if D.ndim==2: ok&=np.triu(np.ones((n,n),bool),5)
        else: ok[:5]=False
        if not ok.any(): continue
        t=np.where(ok,D/(w+1e-300),9.);i=np.unravel_index(t.argmin(),t.shape);o[k]=(float(max(0,-t.min())),float(max(0,-np.min(D[ok]))/np.max(abs(D[ok]))),float(v[i[0]]),float(v[i[-1]]))
    return dict(m=m,sd=sd,N=N,mx=[float(b['mx']) for b in A],K=[float(b['K'][-1,-1]) for b in A],o=o)
if __name__=='__main__':
    m,n,N,p=sys.argv[1],*map(int,sys.argv[2:5]);F='focus.jsonl';old={(r['m'],r['sd'],r['N']) for r in map(json.loads,open(F))} if os.path.exists(F) else set()
    with get_context('fork').Pool(p) as P,open(F,'a') as fh:
        for r in P.imap_unordered(job,[(m,s,N) for s in range(n) if (m,s,N) not in old]): fh.write(json.dumps(r)+'\n');fh.flush()
    R=[r for r in map(json.loads,open(F)) if r['m']==m and r['N']==N];S=[r for r in R if 'o' in r];print(m,N,'pairs',len(S),'skipped',sum('skip' in r for r in R),'midpoint collapses',sum('collapse' in r for r in R),'largest sup mu %.3f, largest K(V,V) %.2f'%(max(max(r['mx']) for r in S),max(max(r['K']) for r in S)))
    for k in S[0]['o']:
        w=sorted([(r['o'][k][0],r['sd'],r['o'][k][1],r['o'][k][2],r['o'][k][3]) for r in S if k in r['o']])[::-1];print('  %-18s worst local violation %.1e (seed %d, share of max %.1e, y %.3g v %.3g) 2nd %.1e, pairs>1e-4: %d'%(k,w[0][0],*w[0][1:],w[1][0],sum(z[0]>1e-4 for z in w)))
