import sys,json,time,os
from inv import *
def seed(S,rng,twist):
    for _ in range(200):
        cz,cr=rng.uniform(.2,2.2,2); a=rng.uniform(.0,1.); az,ar=1.6/np.array([cz,cr])*np.exp(rng.normal(size=2)*.2)
        c=S.fit(cone(cz,cr,az,ar)); d=np.array([a_+2*b_+DEG[k] for k,a_,b_ in S.B.dof]); sc=np.array([[1,1,az*az,1,1,ar*ar,ar*ar,1,1,ar*ar][k] for k,_,_ in S.B.dof])
        c=c+a*rng.normal(size=S.B.N)*sc*rng.uniform(.3,.8)**d
        if S.ok(c) and S.bq(c)[0].max()<0: return c,dict(cz=cz,cr=cr,a=a)
def run(tag,s0,s1,twist,n=6,tmax=1e9):
    S=Solver(n,twist); T=Solver(n+2,twist); out=f'runs/{tag}.jsonl'; os.makedirs('runs/sol',exist_ok=True)
    done={json.loads(l)['seed'] for l in open(out)} if os.path.exists(out) else set(); t0=time.time()
    for sd in range(s0,s1):
        if sd in done: continue
        if time.time()-t0>tmax: break
        r=seed(S,np.random.default_rng(sd),twist)
        if r is None: continue
        c,info=r; t=time.time()
        try:
            c,h=S.newton(c,it=80,stall=12); info.update(seed=sd,m6=h[-1],f6=S.fine(c))
            if h[-1]<1e-2:
                c,h=T.newton(lift(S,T,c),it=40,stall=8); info.update(m8=h[-1],f8=T.fine(c),**summary(T,c))
                if h[-1]<3e-3 and info['amp']>1e-2: np.save(f'runs/sol/{tag}_{sd}.npy',c.astype(np.float32 if 0 else float))
            else: info.update(summary(S,c))
        except Exception as e: info.update(seed=sd,err=repr(e)[:80])
        info['t']=time.time()-t; open(out,'a').write(json.dumps(info)+'\n')
if __name__=='__main__': run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]=='1',tmax=float(sys.argv[5]) if len(sys.argv)>5 else 1e9)
