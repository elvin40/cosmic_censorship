"""optimize at finite amplitude over core data z and s: target X (log-convexity, >=1), XC = X itself wanted < 0 (convexity), or M (ordering). argv: target seed seconds LR n. checkpoint finopt.jsonl"""
from fin import *;import fin;fin.GU=3e-3   # below: roundoff in quotients
def ev(q,LR,N,tg):
    try: r=rep(q[1:],LR,N,.02,5.,abs(q[0]))
    except Exception: return 9.,None
    if r['last']<N-1 or r['n']<N or r['cerr']>.02: return 9.,r
    return r[tg][0],r
if __name__=='__main__':
    tg,sd,T,LR,n=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);rng=np.random.default_rng(sd);t0=time.time()
    while time.time()-t0<T:
        z=np.exp(rng.uniform(-.3,.3)*np.linspace(0,LR,n))*rng.normal(size=n);z/=np.abs(z).max();q=np.r_[rng.uniform(.3,1.5),z]
        while ev(q,LR,241,tg)[0]>=9 and q[0]>.02:q[0]*=.7
        for k in range(3):
            r=minimize(lambda q:ev(q,LR,241,tg)[0],q,method='Powell' if k%2 else 'Nelder-Mead',options=dict(maxfev=900));q=r.x
        o=[ev(q,LR,N,tg)[1] for N in (481,961)];rec=dict(tg=tg,LR=LR,f=float(r.fun),q=q.tolist(),chk=o);open('finopt.jsonl','a').write(json.dumps(rec)+'\n');print(tg,r.fun,[(a['X'],a['M'],a['L'][0],a['wmax'],a['cerr']) if a else 0 for a in o],flush=True)
