"""Search with the curvature amplitude A=mean sqrt|I/6| |V| (inner ball) prescribed first, then released."""
from search import *
class Pin:
    def __init__(p,S,A0,w=.3):
        r=np.array([.15,.4,.65]); u=np.array([-.9,-.45,.05,.5,.95]); R,Uu=np.meshgrid(r,u); p.J=S.B.jets((R*np.sqrt(1-Uu**2)).ravel(),(R*Uu).ravel()); p.A0=A0; p.w=w
    def val(p,U): I,J,V=IJ(U); return .5*np.log(np.abs(I)/6*V*V+1e-12)
    def __call__(p,S,c):
        """hinge: geometric mean of sqrt|I/6| |V| at least A0"""
        U=p.J@c; P=len(U); d=np.log(p.A0)-p.val(U).mean(); h=1e-5
        if d<=0: return np.zeros((1,S.B.N)),np.zeros(1)
        D=np.repeat(U,100,0)+h*np.tile(np.eye(100),(P,1)); D2=np.repeat(U,100,0)-h*np.tile(np.eye(100),(P,1))
        g=(p.val(D)-p.val(D2)).reshape(P,100)/(2*h)/P
        return np.einsum('pk,pkj->j',g,p.J)[None]*p.w,np.array([d*p.w])
def run(tag,s0,s1,twist,n=6,tmax=1e9,A=(.05,1.)):
    S=Solver(n,twist); T=Solver(n+2,twist); out=f'runs/{tag}.jsonl'; os.makedirs('runs/sol',exist_ok=True)
    done={json.loads(l)['seed'] for l in open(out)} if os.path.exists(out) else set(); t0=time.time()
    for sd in range(s0,s1):
        if sd in done: continue
        if time.time()-t0>tmax: break
        rng=np.random.default_rng(sd); r=seed(S,rng,twist)
        if r is None: continue
        c,info=r; t=time.time(); A0=float(np.exp(rng.uniform(*np.log(A))))
        try:
            c,h=S.newton(c,it=60,stall=10,extra=Pin(S,A0)); info.update(seed=sd,A0=A0,mp=S.merit(c)); sp=summary(S,c); info.update(psip=sp['psi'],Dp=sp['D'])
            c,h=S.newton(c,it=60,stall=10); info.update(m6=h[-1],f6=S.fine(c))
            if h[-1]<1e-2:
                c,h=T.newton(lift(S,T,c),it=40,stall=8); info.update(m8=h[-1],f8=T.fine(c),**summary(T,c))
                if h[-1]<3e-3 and info['amp']>1e-2: np.save(f'runs/sol/{tag}_{sd}.npy',c)
            else: info.update(summary(S,c))
        except Exception as e: info.update(seed=sd,err=repr(e)[:80])
        info['t']=time.time()-t; open(out,'a').write(json.dumps(info)+'\n')
if __name__=='__main__': run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]=='1',tmax=float(sys.argv[5]))
