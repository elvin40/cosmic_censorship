"""Prescribe the two pole rates kappa_N, kappa_S of N (nabla_K K=kappa K at the poles), minimise |Ric| over many seeds.
Zeros of the minimum as a function of (kappa_N,kappa_S) are the candidates; flat space with a boost has kappa_N+kappa_S=2."""
from searchB import *
def axis_kappa(S,c):
    """rates and their gradients with respect to c"""
    z=np.linspace(0,1,801); out=[]
    for sg in (1,-1):
        zz=sg*z; V=S._ax[sg][0]@c
        if not (V>0).any(): return None
        i=np.argmax(V>0); 
        if i==0: return None
        z0=z[i-1]-V[i-1]*(z[i]-z[i-1])/(V[i]-V[i-1])
        for _ in range(3):
            J=S.B.jets(np.zeros(1),np.array([sg*z0]))[0]; v,vz,vzz=J[0],J[3],J[9]; b,bz=J[10*PI[(0,3)]],J[10*PI[(0,3)]+3]; z0-=sg*(v@c)/(vz@c)
        k=2-(vz@c)/(2*(b@c)); dz=-v/(vz@c); g=-(vz+(vzz@c)*dz)/(2*(b@c))+(vz@c)/(2*(b@c)**2)*(b+(bz@c)*dz); out.append((k,g))
    return out
class KPin:
    def __init__(p,S,k,w=1.):
        p.k=k; p.w=w; z=np.linspace(0,1,801); S._ax={sg:[S.B.jets(0*z,sg*z)[:,0]] for sg in (1,-1)}
    def __call__(p,S,c):
        r=axis_kappa(S,c)
        if r is None: return np.zeros((2,S.B.N)),np.full(2,3.)
        return np.array([p.w*r[i][1] for i in (0,1)]),np.array([p.w*(p.k[i]-r[i][0]) for i in (0,1)])
def one(sd,k,S,T,twist,tag):
    rng=np.random.default_rng(sd); r=seedB(S,rng,twist)
    if r is None: return None
    c,_=r; d=dict(seed=sd,k0=list(k)); pS,pT=KPin(S,k),KPin(T,k)
    c,h=S.newton(c,it=60,stall=12,extra=pS); d['m6']=float(h[-1])
    if h[-1]<.2:
        c,h=T.newton(lift(S,T,c),it=40,stall=10,extra=pT); d['m8']=float(h[-1]); d.update(summary(T,c)); q=axis_kappa(T,c); d['k']=[float(q[0][0]),float(q[1][0])] if q else None
        if h[-1]<2e-3: np.save(f'runs/sol/{tag}_{sd}.npy',c)
    return d
def run(tag,twist,tmax,sym):
    S,T=Solver(6,twist),Solver(8,twist); out=f'runs/{tag}.jsonl'; done={json.loads(l)['seed'] for l in open(out)} if os.path.exists(out) else set(); t0=time.time(); sd=0
    while time.time()-t0<tmax:
        sd+=1
        if sd in done: continue
        r=np.random.default_rng(10**6+sd); a=r.uniform(.35,1.9); k=(a,a) if sym else (a,r.uniform(.35,1.9))
        try: d=one(sd,k,S,T,twist,tag)
        except Exception as e: d=dict(seed=sd,k0=list(k),err=repr(e)[:80])
        if d: open(out,'a').write(json.dumps(d)+'\n')
if __name__=='__main__':
    if sys.argv[1]=='test':
        S=Solver(6); c=S.fit(cone(4/3,1/3,1.2,4.8)); p=KPin(S,(2/3,2/3)); A,b=p(S,c); print('Kasner kappa',[x[0] for x in axis_kappa(S,c)]); rng=np.random.default_rng(0); d=rng.normal(size=S.B.N)*1e-6
        print('gradient check',A@d,p(S,c)[1]-p(S,c+d)[1])
    else: run(sys.argv[1],sys.argv[2]=='1',float(sys.argv[3]),sys.argv[4]=='1')
