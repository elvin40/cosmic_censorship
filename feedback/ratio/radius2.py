"""Ratio with K compared at fixed radius r on each ray: K(1 ray)=int A dr, A=mu/((1-mu)r); rho_r = max over r of (sum of decreases)/(sum of increases) of d/ds A at fixed r.
scan N eps.. -> radius.jsonl; search gens seeds -> rsearch.jsonl (targets as in search.py). Skip-if-done."""
import json
from search import *
def rad(v,S):
    """per ray: rho_r, index y, P, kappa_r there; also rho_y from the same fields"""
    N=len(v);kd,X1,r,mu,ka=S[0],S[3],S[5],S[6],S[8]
    with np.errstate(all='ignore'): r1=np.where(kd>0,-X1*r/2/kd,0.);kr=np.where(r>0,ka+mu/(1-mu)/r*r1,0.)
    i,j=np.indices((N,N));ok=i<j-1;kr=np.where(ok&np.isfinite(kr),kr,0.);x=np.diff(kr,axis=0,prepend=0.)*ok
    P=np.cumsum(np.maximum(x,0),0);M=np.cumsum(np.maximum(-x,0),0)
    with np.errstate(all='ignore'): w=np.where(P>1e-9*P.max(0),M/P,0.)
    q=np.argmax(np.nan_to_num(w),0);J=np.arange(N);return w[q,J],q,P[q,J],kr[q,J],kr.min(0)
def info(v,h,sides=('b','a'),j0=None):
    C,K,kap,A,S=d(v,h,h,True)
    if C: return None
    N=len(v);p=int(np.argmax(K));w,q,P,k,mn=rad(v,S);o=dict(vK=float(v[p]),Kmax=float(K[p]),krmin=float(mn[N//12:].min()))
    for s,J in (('b',np.arange(j0 or N//12,p+1)),('a',np.arange(max(p+1,j0 or N//12),N))):
        if len(J): j=J[np.argmax(w[J])];i=q[j];o[s]=dict(rho=float(w[j]),v=float(v[j]),y=float(v[i]),r_v=float(S[5,i,j]/v[j]),mu=float(S[6,i,j]),K=float(S[7,i,j]),Kend=float(K[j]),P=float(P[j]),kr=float(k[j]),ky=float(S[8,i,j]),rho_y=float(A[0,J].max()))
    return o
def scan(z):
    k,eps,N=z;key='%s|%g|%d'%z
    try:
        if k[:4]=='ref_' or k[:3] in('pow','log') or eps>.01: v=grid(k,N)
        else: c,ex=centre(k,eps);v=grid(k,N,c,eps,ex)
        h=L[k][1](v+1e-300);return dict(key=key,line=k,eps=eps,N=N,**info(v,h*thr(v,h)*(1-eps)))
    except Exception as e: return dict(key=key,error=repr(e)[:200])
def ev2(v,h,k0,side):
    if not np.abs(h).max()>1e-12 or np.ptp(h)<1e-9*np.abs(h).max(): return 1.
    o=info(v,h*scale(v,h,k0));return -np.log(o[side]['rho']+1e-12) if o and side in o else 1.
def sj(z):
    b,k0,side,sd,g=z;v=vg(b,161);B=refcma.basis(b,v+1e-300);y,x=refcma.cma(lambda a:ev2(v,a@B,k0,side),len(B),sd,g);np.save('best/r_%s_%g_%s_%d.npy'%z[:4],x)
    o=dict(key='%s_%g_%s_%d'%z[:4],basis=b,k0=k0,side=side,search=float(np.exp(-y)))
    for N in (401,801,1601): w=vg(b,N);h=x@refcma.basis(b,w+1e-300);h=h*scale(w,h,k0,40);t=info(w,h);o[str(N)]=dict(t[side],vK=t['vK'],krmin=t['krmin'],eps=float(1-1/thr(w,h,1e-9))) if t and side in t else None
    return o
if __name__=='__main__':
    os.makedirs('best',exist_ok=True);m=sys.argv[1];F={'scan':'radius.jsonl','search':'rsearch.jsonl'}[m];done={json.loads(l)['key'] for l in open(F)} if os.path.exists(F) else set()
    if m=='scan': J=[(k,e,int(N)) for N in sys.argv[2].split(',') for e in map(float,sys.argv[3].split(',')) for k in L if '%s|%g|%s'%(k,e,N) not in done];f=scan
    else: J=[(b,k0,s,sd,int(sys.argv[2])) for sd in range(int(sys.argv[3])) for k0 in (.3,.7,1.2,1.8) for s in 'ab' for b in ('ker','cos','two','far','rough') if '%s_%g_%s_%d'%(b,k0,s,sd) not in done];f=sj
    with get_context('fork').Pool(8) as p,open(F,'a') as fh:
        for r in p.imap_unordered(f,J): fh.write(json.dumps(r)+'\n');fh.flush()
