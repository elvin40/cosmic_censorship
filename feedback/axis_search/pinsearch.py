"""Search with prescribed pole rates. Every known solution has kappa_N=kappa_S (Killing field d_z) or is flat with kappa_N+kappa_S=2.
batch U: |kN-kS|>=.05 and |kN+kS-2|>=.1, so all known solutions are excluded by the constraint. batch E: kN=kS from a target list (4/5, 6/7, ...) and a range.
Seeds: curved slices, random non-ellipsoidal shape z=az Z exp(polynomial(rho^2)), metric functions exp(random polynomials in Z, rho^2)."""
import sys; sys.path.insert(0,'<repo>/feedback/vertex_search')
from kap import *; from pinned import Pin
OUT='<repo>/feedback/axis_search/runs/'
def seedC(S,rng,twist):
    for _ in range(80):
        k,c=np.exp(rng.uniform(np.log(.15),np.log(1.6))),np.exp(rng.uniform(np.log(.15),np.log(2.))); al=rng.uniform(0,2.); sg=rng.choice([.1,.3,.6]); h1,h2=rng.normal(0,.7),rng.normal(0,.5)
        ar=min(1.18/np.sqrt(1+al)*np.exp(.15*rng.normal()+.1),.97/np.sqrt(max(al,1e-9))); st=rng.bit_generator.state
        for az in np.exp(np.linspace(-2.4,2.4,13)):
            def f(x,z):
                rng.bit_generator.state=st; o=0*x; n=np.sqrt(1-al*(ar*x)**2); A=np.exp(rp(rng,x,z,sg,False)); B=np.exp(rp(rng,x,z,sg,False)); C2=A*np.exp(x*x*rp(rng,x,z,sg,False)); a=x*rp(rng,x,z,1.5*sg,False) if twist else o
                r=ar*x; w=x*x; Hh=np.exp(h1*w+h2*w*w); dP=h1+2*h2*w
                dn=np.stack([k*n,-al*ar*ar*x/n,o,o],1); dX=np.stack([k*r,ar+o,o,o],1); dY=np.stack([o,o,ar+o,o],1); dz=az*np.stack([c*z*Hh,z*Hh*dP*2*x,o,Hh],1); e=dz+a[:,None]*dY; T=lambda q,t:np.einsum('p,pa,pb->pab',q,t,t)
                return np.nan_to_num(-T(A,dn)+T(A,dX)+T(B,e)+T(C2,dY),nan=0.,posinf=0,neginf=0)
            co=S.fit(f)
            if S.ok(co) and S.bq(co)[0].max()<-.03: return co
    return None
def target(batch,sd):
    r=np.random.default_rng(5*10**6+sd)
    if batch=='C':                                 # positive control: rates of known solutions
        g=2/(2+np.sqrt(2-1/np.array([2.,3.]))); return [(2/3,2/3),(g[0],g[0]),(.5,1.5),(1.3,.7),(g[1],g[1])][sd%5]
    if batch in 'EG':
        t=[.8,6/7,8/9,.4,.5][sd%10] if sd%10<5 else r.uniform(1.05,1.9); return (t,t)
    while True:
        a,b=r.uniform(.35,1.9,2)
        if abs(a-b)>=.05 and abs(a+b-2)>=.1: return (a,b)
class Both:
    '''pole rates plus a lower bound on the geometric mean curvature (batch W, G)'''
    def __init__(p,S,k,A0): p.a=KPin(S,k); p.b=Pin(S,A0,w=.6)
    def __call__(p,S,c): A,b=p.a(S,c); B,d=p.b(S,c); return np.vstack([A,B]),np.append(b,d)
def one(batch,sd,S,T,V,twist):
    k=target(batch,sd); rng=np.random.default_rng(sd); c=seedC(S,rng,twist); d=dict(seed=sd,k0=[float(v) for v in k],tw=twist); A0=float(np.exp(rng.uniform(np.log(.05),np.log(.6)))) if batch in 'WG' else 0
    pin=(lambda S:Both(S,k,A0)) if A0 else (lambda S:KPin(S,k)); d['A0']=A0
    if c is None: d['err']='no seed'; return d
    c,h=S.newton(c,it=60,stall=12,extra=pin(S)); d['m6']=float(h[-1])
    if h[-1]<.12:
        c,h=T.newton(lift(S,T,c),it=50,stall=12,extra=pin(T)); d['m8']=float(h[-1]); d['f8']=float(T.fine(c)); U=T
        if h[-1]<1.5e-2:
            c,h=V.newton(lift(T,V,c),it=50,stall=12,extra=pin(V)); d['m10']=float(h[-1]); d['f10']=float(V.fine(c)); U=V
            np.save(OUT+f'{batch}_{sd}.npy',c.astype(np.float32) if h[-1]>5e-3 else c)
        d.update(summary(U,c)); q=axis_kappa(U,c); d['k']=[float(q[0][0]),float(q[1][0])] if q else None
    return d
def run(batch,s0,s1,tmax):
    So={(n,t):Solver(n,t) for n in (6,8,10) for t in (False,True)}; out=OUT+batch+'.jsonl'; done={json.loads(l)['seed'] for l in open(out)} if os.path.exists(out) else set(); t0=time.time()
    for sd in range(s0,s1):
        if sd in done: continue
        if time.time()-t0>tmax: break
        tw=bool((sd//10)%2); t=time.time()
        try: d=one(batch,sd,*[So[n,tw] for n in (6,8,10)],tw)
        except Exception as e: d=dict(seed=sd,k0=list(target(batch,sd)),tw=tw,err=repr(e)[:80])
        d['t']=round(time.time()-t,1); open(out,'a').write(json.dumps(d)+'\n')
if __name__=='__main__': run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]))
