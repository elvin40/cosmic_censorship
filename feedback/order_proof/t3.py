"""Attack on (F): D_h(f) >= e^{K(y,v)} D_0(f). Local test functions: smooth bumps, centers spread, plus bumps that accumulate at one ray c. Reports min over labels of gen. eigenvalue / e^K, only on well-resolved directions."""
import sys;sys.path[:0]=['../ratio'];from two import *
import importlib,json,time
from multiprocessing import get_context
import data as RD
def basis(v,n,seed):
    R=v[-1];g=np.random.default_rng(seed);out=[]
    for i in range(n):
        m=i%3
        if m==0: c,w=g.uniform(0,R),R*np.exp(g.uniform(np.log(.04),np.log(.4)))
        elif m==1: w=R*np.exp(g.uniform(np.log(.03),np.log(.3)));c=0*w
        else: c=g.uniform(0,.5)*R;w=R*np.exp(g.uniform(np.log(.03),np.log(.1)))
        x=np.exp(-((v-c)/w)**2);out.append(x*np.cos(g.uniform(0,3)*(v-c)/w) if i%2 else x)
    return np.array(out)
def job(z):
    k,x,N,seed=z
    try:
        v=RD.grid(k,N)
        if v[0]!=0: v=np.r_[0,v]
        h=RD.L[k][1](v+1e-300);h=h*thr(v,h)*(1-x);F=basis(v,12,seed);t=time.time()
        c,K,kk=resp(v,h,F)
        if c: return dict(z=z,code=int(c))
        _,_,k0=resp(v,0*v,F);b=(9,);ba=(9,);neg=9;N=len(v)
        for i in range(N//16,N,N//32):
            for j in range(max(i,N//12),N,N//32):
                A,B=mat(kk[:,i,j],12),mat(k0[:,i,j],12);s,Q=np.linalg.eigh(B);ok=s>1e-6*s[-1];Q=Q[:,ok]/np.sqrt(s[ok]);e=np.linalg.eigvalsh(Q.T@A@Q)[0];q=e/np.exp(K[i,j]);neg=min(neg,e)
                if q<b[0]: b=(q,v[i],v[j],K[i,j],e)
                if i==j and q<ba[0]: ba=(q,v[i],v[j],K[i,j],e)
        return dict(z=z,all=[float(a) for a in b],arr=[float(a) for a in ba],mineig=float(neg),Kmax=float(np.diag(K).max()),t=time.time()-t)
    except Exception as e: return dict(z=z,err=repr(e)[:200])
if __name__=='__main__':
    N=int(sys.argv[1]);J=[(k,x,N,s) for s in range(int(sys.argv[2])) for x in (.3,.1,.01,.001) for k in RD.L]
    fn='t3_%d.jsonl'%N;done=[json.loads(l)['z'] for l in open(fn)] if __import__('os').path.exists(fn) else []
    J=[z for z in J if list(z) not in done];print(len(J))
    with get_context('fork').Pool(8) as p,open(fn,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
