"""Random seeds of strong field with curved slices: K=k(eta d_eta+rho d_rho)+c z d_z, metric functions exp(random polynomials in rho^2,z), no Killing field d_z.
Newton at n=n0 with a lower bound on the geometric-mean curvature (if A0>0), release, then n0+2 (and n0+4 if not identified)."""
from pinned import *
from exact import pull,g_j,g_eps,setup
def rp(rng,x,z,sg,even):
    w=x*x; m=[1+0*x,w,z*z,w*z*z,w*w]+([] if even else [z,z**3,w*z]); return sum(sg*rng.normal()*q for q in m)
def seedB(S,rng,twist):
    for _ in range(60):
        k,c=np.exp(rng.uniform(np.log(.15),np.log(1.2))),np.exp(rng.uniform(np.log(.3),np.log(1.8))); al=rng.uniform(0,1.3); sg=rng.choice([.1,.3,.6]); even=rng.random()<.35
        ar=min(1.18/np.sqrt(1+al)*np.exp(.15*rng.normal()+.1),.97/np.sqrt(max(al,1e-9))); st=rng.bit_generator.state
        for az in np.exp(np.linspace(-2.2,2.2,12)):
            def f(x,z):
                rng.bit_generator.state=st; n=np.sqrt(1-al*(ar*x)**2); A=np.exp(rp(rng,x,z,sg,even)); B=np.exp(rp(rng,x,z,sg,even)); C2=A*np.exp(x*x*rp(rng,x,z,sg,even)); a=x*rp(rng,x,z,1.5*sg,even) if twist else 0*x
                return pull(x,z,n,A,B,a,C2,k,c,al,ar,az)
            co=S.fit(f)
            if S.ok(co) and S.bq(co)[0].max()<-.03: return co,dict(k=k,c=c,al=al,sg=float(sg),even=bool(even))
    return None
def go(S,T,V,c,info,tag,sd,A0):
    if A0>0: c,h=S.newton(c,it=40,stall=8,extra=Pin(S,A0)); info['mp']=float(S.merit(c)); info['psip']=summary(S,c)['psi']
    c,h=S.newton(c,it=70,stall=12); info.update(m6=h[-1],f6=S.fine(c))
    if h[-1]<3e-2:
        c,h=T.newton(lift(S,T,c),it=40,stall=8); info.update(m8=h[-1],f8=T.fine(c),**summary(T,c)); U=T
        known=info['amp']<1e-2 and info['psi']<1e-2 or info['D']<1e-2
        if not known and h[-1]<2e-2:
            c,h=V.newton(lift(T,V,c),it=40,stall=8); info.update(m10=h[-1],f10=V.fine(c),**summary(V,c)); U=V
        if h[-1]<3e-3 and info['amp']>1e-2: np.save(f'runs/sol/{tag}_{sd}.npy',c)
    else: info.update(summary(S,c))
def run(tag,s0,s1,twist,n=6,tmax=1e9,pin=.5):
    S,T,V=[Solver(n+q,twist) for q in (0,2,4)]; out=f'runs/{tag}.jsonl'; os.makedirs('runs/sol',exist_ok=True)
    done={json.loads(l)['seed'] for l in open(out)} if os.path.exists(out) else set(); t0=time.time()
    for sd in range(s0,s1):
        if sd in done: continue
        if time.time()-t0>tmax: break
        rng=np.random.default_rng(sd); A0=float(np.exp(rng.uniform(np.log(.05),np.log(.5)))) if rng.random()<pin else 0.
        r=seedB(S,rng,twist); t=time.time()
        if r is None: info=dict(seed=sd,err='no seed')
        else:
            c,info=r; info.update(seed=sd,A0=A0,psi0=summary(S,c)['psi'],m0=S.merit(c))
            try: go(S,T,V,c,info,tag,sd,A0)
            except Exception as e: info['err']=repr(e)[:80]
        info['t']=time.time()-t; open(out,'a').write(json.dumps(info)+'\n')
if __name__=='__main__':
    if sys.argv[1]=='control':
        rng=np.random.default_rng(0)
        for kind,p,al in (('j',2,.7),('j',2,1.0),('j',3,1.),('eps',.6,.3),('eps',1.,.5)):
            for ns in (0,.02,.05):
                tw=kind=='eps'; S,T,V=[Solver(q,tw) for q in (6,8,10)]; c,par=setup(S,kind,p,al)
                if c is None: print(kind,p,al,'no ball'); continue
                info={}; go(S,T,V,c+ns*rng.normal(size=S.B.N)*np.abs(c).max()*.6**np.array([a+2*b for _,a,b in S.B.dof]),info,'ctl',f'{kind}{p}_{al}_{ns}',0); print(kind,p,al,ns,{k:float('%.4g'%v) for k,v in info.items()},flush=True)
    else: run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]=='1',tmax=float(sys.argv[5]),n=int(sys.argv[6]) if len(sys.argv)>6 else 6)
