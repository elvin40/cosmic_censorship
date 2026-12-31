"""Homothetic vertices without continuous symmetry: invariant under a finite group acting on y. usage: finite.py tag group n0 seed0 seed1 tmax"""
from pins import *
import time,json
def seed(S,rng):
    g=S.B.group; cub=g in('Th','T','Td','O','Oh','D3d','D3','C3v'); tet=g in('D4h','D4','D2d','C4v')
    for _ in range(300):
        c=np.exp(rng.uniform(np.log(.25),np.log(2.2),3))
        if cub: c[:]=c[0] if rng.random()<.5 else 1.
        if tet: c[1]=c[0]
        if rng.random()<.3: c[:]=1.                        # flat start + large noise
        a=1.06/np.sqrt(c.min()*c)*np.exp(.1*rng.uniform(0,1)); u=S.fit(diagcone(c,a)); sg=rng.choice([.1,.3,.6,1.]); 
        am=np.append(1,a); sc=np.array([am[PAIR[S.B.key(j)[0]][0]]*am[PAIR[S.B.key(j)[0]][1]] for j in range(S.N)])
        u=u+sg*sc*rng.normal(size=S.N)*rng.uniform(.3,.8)**S.B.deg*(S.B.deg>0)
        if S.ok(u) and S.bq(u)[0].max()<0: return u,dict(c=c.tolist(),sg=float(sg))
def run(tag,group,n0,s0,s1,tmax):
    S=Solver(Cub(n0,group)); T=Solver(Cub(n0+2,group)); V=Solver(Cub(n0+4,group)); os.makedirs('runs/sol',exist_ok=True); fn=f'runs/{tag}.jsonl'
    done={json.loads(l)['seed'] for l in open(fn)} if os.path.exists(fn) else set(); t0=time.time()
    for sd in range(s0,s1):
        if sd in done: continue
        if time.time()-t0>tmax: break
        rng=np.random.default_rng(sd); r=seed(S,rng)
        if r is None: r=dict(seed=sd,err='noseed'); open(fn,'a').write(json.dumps(r)+'\n'); continue
        u,i=r; t=time.time(); A0=float(np.exp(rng.uniform(np.log(.05),np.log(3.)))) if rng.random()<.75 else 0; i.update(seed=sd,A0=A0)
        try:
            if A0: u,H=S.newton(u,it=40,stall=8,ex=curvpin(S,A0)); i['mp']=float(S.merit(u))
            u,H=S.newton(u,it=60,stall=10); i.update(m0=H[-1],amp0=rms(S,u))
            if H[-1]<5e-2 and i['amp0']>1e-3:
                u,H=T.newton(lift(S,T,u),it=40); i.update(m1=H[-1],amp1=rms(T,u))
                if H[-1]<1e-2 and i['amp1']>1e-3:
                    u,H=V.newton(lift(T,V,u),it=30); i.update(m2=H[-1],f2=V.fine(u),amp2=rms(V,u),X=float(center(V,u)[0]/16),rank=rank(V,u))
                    if H[-1]<3e-3 and i['amp2']>1e-3: np.save(f'runs/sol/{tag}_{sd}.npy',u)
        except Exception as e: i['err']=repr(e)[:90]
        i['t']=time.time()-t; open(fn,'a').write(json.dumps(i)+'\n')
def show(fn):
    R=[json.loads(l) for l in open(fn)]; k=lambda r:r.get('m2',r.get('m1',r.get('m0',9)) if r.get('amp1',r.get('amp0',0))>1e-3 else 9)
    fl=sum(1 for r in R if r.get('m0',9)<1e-3 and r.get('amp2',r.get('amp1',r.get('amp0',9)))<=1e-3)
    print(fn,'seeds',len(R),'noseed/err',sum('err' in r for r in R),'flat',fl,'m0>5e-2',sum(r.get('m0',0)>5e-2 for r in R),'reached 3rd level',sum('m2' in r for r in R),'median t %.1f'%np.median([r.get('t',0) for r in R]))
    for r in sorted(R,key=k)[:14]:
        if k(r)<9: print('  ',r['seed'],{a:([float('%.2g'%x) for x in r[a]] if a=='rank' else float('%.3g'%r[a])) for a in('A0','m0','amp0','m1','amp1','m2','f2','amp2','X','rank') if a in r})
if __name__=='__main__':
    if sys.argv[1]=='show': [show(f) for f in sys.argv[2:]]
    else: run(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]))
