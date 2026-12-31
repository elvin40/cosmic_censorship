"""Validation: recover the threshold solution from a perturbed center function and period. Reduced solver (5, then 10 harmonics), then collocation Newton (24,52)->(48,80). Residual landscape along amplitude and period."""
import warnings; warnings.filterwarnings('ignore')
from search import *
def y0(K): c=np.fft.fft(np.load('thr_center480.npy'))/480; return np.r_[np.array([[2*c[k].real,-2*c[k].imag] for k in range(1,2*K,2)]).ravel(),np.log(P0)]
def J(a):
    amp,s=a; S=Shoot(5,120); y=y0(5); r=np.random.default_rng(s); d=r.normal(size=len(y))*np.r_[np.repeat(1/S.k,2),.3]; y=y+d*amp*np.linalg.norm(y[:-1])/np.linalg.norm(d); st=(np.exp(y[-1]),np.linalg.norm(y[:-1]-y0(5)[:-1])/np.linalg.norm(y0(5)[:-1])); q=S.solve(y,max_nfev=40); S2=Shoot(10,160); y=np.r_[q.x[:10],np.zeros(10),q.x[10:]]; q=S2.solve(y,max_nfev=25)
    if np.linalg.norm(q.fun)>1e-3: return amp,s,st,np.linalg.norm(q.fun),None
    p,v,out=polish(q.x,S2,True,((24,52),(48,80))); return amp,s,st,np.linalg.norm(q.fun),(1/v[p.n],float(floquet(p,v)[1][0])) if v is not None else None
if __name__=='__main__':
    S=Shoot(5,120); y=y0(5); m=int(12*120/P0)
    for nm,k,V in (('amplitude',slice(0,-1),(.3,.5,.7,.9,1,1.1,1.3,1.6,2)),('period',None,(.5,.7,.9,1,1.1,1.3,1.6))):
        o=[]
        for f in V:
            z=y.copy()
            if k is None: z[-1]+=np.log(f)
            else: z[k]*=f
            o.append((f,round(float(np.linalg.norm(S.res(z))),4)))
        print(nm,o,flush=True)
    with Pool(8) as P: R=P.map(J,[(a,s) for a in (.1,.2,.4,.8) for s in range(8)],1)
    for a in (.1,.2,.4,.8): q=[r for r in R if r[0]==a]; g=[r[4] for r in q if r[4] and abs(r[4][0]-3.44545)<1e-3]; print('perturbation',a,'recovered',len(g),'of',len(q),'P range',min(x[0] for x in g) if g else '',max(x[0] for x in g) if g else '','rate',sorted({round(x[1],4) for x in g}),'start periods',np.round([r[2][0] for r in q],2),flush=True)
