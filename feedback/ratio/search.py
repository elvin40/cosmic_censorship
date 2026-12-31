"""Adversarial search: maximize rho at prescribed largest central value Kmax=k0 (amplitude found by bisection). side a: all rays; b: rays up to the ray of largest K.
search.jsonl (skip-if-done), best/<name>.npy; best data re-evaluated at 401, 801, 1601 rays. Uses the referee's cma() and basis()."""
import json
from data import *
from multiprocessing import get_context
def vg(b,N): return dn.grid(4.,N,0.,.1,.6) if b=='ker' else dn.grid(8.,N,0.,.5,.5) if b=='far' else refcma.vgrid(b,N)
def scale(v,h,k0,it=16):
    f=lambda x:(lambda r:r[0]!=0 or np.nanmax(r[2])>=k0)(dn.run(v,x*h))
    lo=0;hi=.2/np.abs(h).max()
    while not f(hi): lo=hi;hi*=1.6
    if lo==0:
        lo=hi
        while f(lo): hi=lo;lo/=1.6
    for _ in range(it):
        m=(lo+hi)/2
        if f(m): hi=m
        else: lo=m
    return lo
def ev(v,h,k0,side,info=False,it=16):
    if not np.abs(h).max()>1e-12 or np.ptp(h)<1e-9*np.abs(h).max(): return 1.
    h=h*scale(v,h,k0,it);C,K,kap,A,_=d(v,h,h);N=len(v)
    if C: return 1.
    p=int(np.argmax(K));J=np.arange(N//12,(p+1 if side=='b' else N))
    if len(J)==0: return 1.
    j=J[np.argmax(A[0,J])]
    if not info: return -np.log(A[0,j]+1e-12)
    i=int(A[1,j]);t=thr(v,h,1e-9);return dict(rho=float(A[0,j]),v=float(v[j]),y=float(v[i]),vK=float(v[p]),r_v=float(A[12,j]),mu=float(A[13,j]),K=float(A[14,j]),Kend=float(K[j]),P=float(A[2,j]),kappa=float(A[2,j]-A[3,j]),kKmin=float(A[23,J].min()),eps=float(1-1/t))
def job(z):
    b,k0,side,sd,g=z;v=vg(b,201);B=refcma.basis(b,v+1e-300);y,x=refcma.cma(lambda a:ev(v,a@B,k0,side),len(B),sd,g);np.save('best/%s_%g_%s_%d.npy'%z[:4],x)
    o=dict(key='%s_%g_%s_%d'%z[:4],basis=b,k0=k0,side=side,search=float(np.exp(-y)))
    for N in (401,801,1601): w=vg(b,N);o[str(N)]=ev(w,x@refcma.basis(b,w+1e-300),k0,side,True,40)
    return o
if __name__=='__main__':
    os.makedirs('best',exist_ok=True);F='search.jsonl';done={json.loads(l)['key'] for l in open(F)} if os.path.exists(F) else set()
    J=[(b,k0,s,sd,int(sys.argv[1])) for sd in range(int(sys.argv[2])) for k0 in (.3,.7,1.2,1.8) for s in 'ab' for b in ('ker','cos','two','far','rough') if '%s_%g_%s_%d'%(b,k0,s,sd) not in done]
    with get_context('fork').Pool(9) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
