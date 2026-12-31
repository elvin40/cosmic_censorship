"""Echoing axisymmetric twist-free vacuum vertices. usage: echo.py tag refl(0/1) seed0 seed1 tmax [om_lo om_hi]"""
from pins import *
import time,json
def seed(S,rng,lo,hi):
    for _ in range(300):
        c=np.exp(rng.uniform(np.log(.25),np.log(2.),3)); c[1]=c[0]
        if rng.random()<.35: c[:]=1.
        a=1.06/np.sqrt(c.min()*c)*np.exp(.1*rng.uniform()); om=np.exp(rng.uniform(np.log(lo),np.log(hi))); u=S.fit(diagcone(c,a),om); sg=rng.choice([.1,.3,.6])
        sc=np.array([[1,1,a[2]**2,1,1,a[0]**2,a[0]**2][k] for k,_,_ in S.B.dof]); q=rng.uniform(.3,.8); N=S.B.N
        nz=np.array([rng.normal(size=N)*sc*q**S.B.deg*.6**max(m-1,0) for m in S.md])
        u[:-1]+=sg*nz.ravel()
        if S.ok(u) and S.bq(u)[0].max()<.02: return u,dict(c=c.tolist(),sg=float(sg),om0=float(om))
def st(S,u): X=center(S,u)/16; return dict(X=float(X.mean()),dX=float(X.std()),om=float(u[-1]),amp=rms(S,u))
def run(tag,refl,s0,s1,tmax,lo=1.2,hi=14.):
    S,T,V=[Solver(Axi(n,refl=refl),M=M) for n,M in ((6,3),(8,5),(10,7))]; os.makedirs('runs/sol',exist_ok=True); fn=f'runs/{tag}.jsonl'
    done={json.loads(l)['seed'] for l in open(fn)} if os.path.exists(fn) else set(); t0=time.time()
    for sd in range(s0,s1):
        if sd in done: continue
        if time.time()-t0>tmax: break
        rng=np.random.default_rng(sd); r=seed(S,rng,lo,hi)
        if r is None: open(fn,'a').write(json.dumps(dict(seed=sd,err='noseed'))+'\n'); continue
        u,i=r; t=time.time(); E0=float(np.exp(rng.uniform(np.log(.02),np.log(2.)))); i.update(seed=sd,E0=E0)
        try:
            u,H=S.newton(u,it=50,stall=10,ex=echopin(S,E0)); i.update(mp=float(S.merit(u)),dXp=st(S,u)['dX'],omp=float(u[-1]))
            u,H=S.newton(u,it=60,stall=10); a=st(S,u); i.update(m0=H[-1],s0=a)
            if H[-1]<6e-2 and a['dX']>2e-3:
                u,H=T.newton(lift(S,T,u),it=40); a=st(T,u); i.update(m1=H[-1],s1=a,f1=T.fine(u))
                if H[-1]<2e-2 and a['dX']>2e-3:
                    u,H=V.newton(lift(T,V,u),it=30); i.update(m2=H[-1],s2=st(V,u),f2=V.fine(u)); np.save(f'runs/sol/{tag}_{sd}.npy',u)
        except Exception as e: i['err']=repr(e)[:90]
        i['t']=time.time()-t; open(fn,'a').write(json.dumps(i)+'\n')
def show(fn):
    R=[json.loads(l) for l in open(fn)]; L=lambda r:r.get('s2',r.get('s1',r.get('s0'))); ok=[r for r in R if L(r)]
    print(fn,'seeds',len(R),'noseed/err',sum('err' in r for r in R),'flat',sum(r['m0']<1e-2 and L(r)['dX']<2e-3 and L(r)['amp']<5e-3 for r in ok),'homothetic nonflat',sum(r['m0']<1e-2 and L(r)['dX']<2e-3 and L(r)['amp']>=5e-3 for r in ok),'not converged (m0>6e-2)',sum(r['m0']>6e-2 for r in ok),'level2',sum('m1' in r for r in R),'level3',sum('m2' in r for r in R),'median t %.1f'%np.median([r.get('t',0) for r in R]))
    k=lambda r:r.get('m2',r.get('m1',r['m0'])) if L(r)['dX']>2e-3 else 99
    for r in sorted(ok,key=k)[:16]:
        if k(r)<99: print('  ',r['seed'],{a:float('%.3g'%r[a]) for a in('E0','mp','m0','m1','f1','m2','f2') if a in r},{a:float('%.3g'%b) for a,b in L(r).items()})
if __name__=='__main__':
    if sys.argv[1]=='show': [show(f) for f in sys.argv[2:]]
    else: run(sys.argv[1],sys.argv[2]=='1',int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),*[float(x) for x in sys.argv[6:]])
