"""Smallest Ricci residual at prescribed strength. echo: rms echo of X(s) at the center >= E0, frequency om fixed; group: rms curvature >= A0. Three resolutions, pins kept."""
from pins import *
import echo,finite,json,time
def ompin(om0,wt=3.):
    def ex(S,u,der):
        e=np.zeros((1,S.N)); e[0,-1]=wt; return np.array([wt*(u[-1]-om0)]),(e if der else None)
    return ex
def go(L,u,pin):
    o=[]
    for i,S in enumerate(L):
        if i: u=lift(L[i-1],S,u)
        u,H=S.newton(u,it=45,stall=9,ex=pin(S)); o.append(float(S.merit(u)))
        if not np.isfinite(o[-1]) or o[0]>.6: break
    return u,o
if __name__=='__main__':
    t0=time.time(); mode=sys.argv[1]; tmax=float(sys.argv[2]); fn=f'runs/pinscan_{mode}.jsonl'; done={tuple(json.loads(l)['key']) for l in open(fn)} if os.path.exists(fn) else set()
    if mode=='echo':
        L=[Solver(Axi(n,refl=True),M=M) for n,M in ((6,3),(8,5),(10,7))]; keys=[('eR',om,E,s) for s in range(4) for E in (.03,.1,.3,1.) for om in (1.5,2.5,4.,6.5,11.)]
    else: LL={g:[Solver(Cub(n,g)) for n in (8,10,12)] for g in ('Oh','Td','Th','O','T')}; keys=[(g,0.,A,s) for s in range(6) for g in LL for A in (.02,.1,.5,2.)]
    for k in keys:
        if k in done or time.time()-t0>tmax: continue
        rng=np.random.default_rng(abs(hash(str(k)))%2**31 if 0 else int(1e4*k[1]+1e3*k[2]+7*k[3])+len(k[0])*31+ord(k[0][-1]))
        if mode=='echo':
            r=echo.seed(L[0],rng,k[1]*.999,k[1]*1.001); pin=lambda S:both(echopin(S,k[2]),ompin(k[1]))
        else: L=LL[k[0]]; r=finite.seed(L[0],rng); pin=lambda S:curvpin(S,k[2])
        if r is None: continue
        t=time.time(); u,o=go(L,r[0],pin); d=dict(key=k,m=o,t=time.time()-t)
        if mode=='echo' and len(o)==3: d.update(echo.st(L[2],u),fine=L[2].fine(u))
        open(fn,'a').write(json.dumps(d)+'\n'); print(json.dumps(d),flush=True)
