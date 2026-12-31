"""Task 2: approach to the threshold, rays split at the ray of largest K. near.jsonl, skip-if-done.
b: rays v<=v_K (v_K: ray of largest K(v,v)); a: rays beyond. For each: max rho, its place; for the beyond ray also P, M, kappa, 2K at that place. prof: rho at v=v_K(1-+x)."""
import json
from data import *
from multiprocessing import get_context
def job(z):
    k,eps,N=z;key='%s|%g|%d'%z
    try:
        c,ex=centre(k,eps);v=grid(k,N,c,eps,ex);h=L[k][1](v+1e-300);t=thr(v,h,1e-14);h=h*t*(1-eps);C,K,kap,A,_=d(v,h,h)
        if C: return dict(key=key,error='code %d'%C)
        p=int(np.nanargmax(K));o=dict(key=key,line=k,eps=eps,N=N,vK=float(v[p]),Kmax=float(K[p]),kapmax=float(kap[p]))
        for n,J in (('b',np.arange(N//25,p+1)),('a',np.arange(p+1,N))):
            if len(J)==0: continue
            j=J[int(np.argmax(A[0,J]))];i=int(A[1,j]);o[n]=dict(rho=float(A[0,j]),v=float(v[j]),y=float(v[i]),r_v=float(A[12,j]),mu=float(A[13,j]),Kthere=float(A[14,j]),Kend=float(K[j]),P=float(A[2,j]),M=float(A[3,j]),kappa=float(A[2,j]-A[3,j]),kapend=float(kap[j]),ymed=float((v[A[11,J].astype(int)]/v[J])[A[20,J]>1e-12].min()) if (A[20,J]>1e-12).any() else None,PK=float(A[15,J].max()),MK2=float((A[20,J]/np.maximum(K[J]*kap[J],1e-300)).max()))
        o['prof']=[(x,float(A[0,min(np.searchsorted(v,v[p]*(1+x)),N-1)])) for x in (-.5,-.2,-.1,-.03,-.01,-.003,-.001,0,.001,.003,.01,.03,.1,.2,.5,1.,3.,10.)];return o
    except Exception as e: return dict(key=key,error=repr(e)[:200])
if __name__=='__main__':
    F='near.jsonl';done={json.loads(l)['key'] for l in open(F)} if os.path.exists(F) else set()
    X=['control','pair','far','ker','inner','rand0','rand1','rand3','ker_0.05_1_1.5','ker_0.2_-1_1.5','far_9_0.4_0.1','dbl0_-0.001','dbl0_0.001','dbl3_-0.001','echo0','echo1','echo3','echo6','fam1.9444_1.8322','lead0','lead1','lead2','osc12','rough0']
    J=[(k,e,N) for N in map(int,sys.argv[1].split(',')) for e in map(float,sys.argv[2].split(',')) for k in X if '%s|%g|%d'%(k,e,N) not in done]
    with get_context('fork').Pool(8) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
