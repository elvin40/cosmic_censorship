"""Control: the echoing spherical scalar-field solution (Delta=3.4453, omega=1.82370), found from random seeds by the same solver."""
from core import *
import time,json
def seed(S,rng):
    A=rng.uniform(.4,1.)*(1 if rng.random()<.5 else 1); om=rng.uniform(1.6,2.1); a=rng.uniform(1.1,1.5); p=rng.uniform(0,2*np.pi); q=rng.normal(size=4)
    def f(th,Y):
        r2=(Y**2).sum(1); o=np.zeros((len(Y),11)); g=diagcone([1,1,1],[a]*3)(th,Y)
        for i,(k,l) in enumerate(PAIR): o[:,i]=g[:,k,l]
        o[:,10]=A*(np.cos(th)*(1+.6*q[0]*r2)+np.sin(th)*q[1]*r2+.15*(q[2]*np.cos(3*th)+q[3]*np.sin(3*th))*(1-r2)); return o
    return S.fit(f,om)
def pin(A,wt=3.):
    def ex(S,u,der):
        n=S.B.n; L=np.zeros(S.B.N); L[4*(n+1):]=(-1.)**np.arange(n+1); c,_=S.split(u); r=wt*np.array([c[1]@L-A,c[2]@L]); 
        if not der: return r,None
        E=np.zeros((2,S.N)); E[0,S.B.N:2*S.B.N]=wt*L; E[1,2*S.B.N:3*S.B.N]=wt*L; return r,E
    return ex
if __name__=='__main__':
    t0=time.time(); out=open('runs/chop_near.jsonl','a'); hit=0
    S=Solver(Sph(10),M=5,parity=True,over=12); T=Solver(Sph(14),M=9,parity=True,over=20); V=Solver(Sph(22),M=13,parity=True,over=26)
    for sd in range(int(sys.argv[1]),int(sys.argv[2])):
        rng=np.random.default_rng(sd); u=seed(S,rng)*S.ma; m0=S.merit(u)
        if not np.isfinite(m0): continue
        A0=float(np.exp(rng.uniform(np.log(.45),np.log(1.1)))); u,H=S.newton(u,it=60,stall=12,ex=pin(A0)); mp=S.merit(u); omp=u[-1]; u,H=S.newton(u,it=80,stall=16); c,om=S.split(u); r=dict(seed=sd,A0=A0,mp=mp,omp=omp,m0=m0,m=H[-1],om=om,phi=float(np.sqrt((c[:,4*9]**2).sum())))
        if H[-1]<8e-3 and r['phi']>.1 and 1.<om<5.5:
            v,H=T.newton(lift(S,T,u),it=80,stall=25); r.update(m2=H[-1],om2=v[-1],f2=T.fine(v)); hit+=1
            if H[-1]<3e-3: v,H=V.newton(lift(T,V,v),it=25); r.update(m3=H[-1],om3=v[-1],f3=V.fine(v)); np.save('runs/chop_near.npy',v)
        out.write(json.dumps(r)+'\n'); out.flush(); print(json.dumps({k:float('%.6g'%x) for k,x in r.items()}),flush=True)
        if time.time()-t0>240: break
