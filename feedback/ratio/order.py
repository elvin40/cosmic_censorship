"""Order at every (y,v): minimum over all cones and rays of kappa/K and of kappa/(2(e^K-1)). order.jsonl, skip-if-done. Also first check of rate = h_v^2 (v-y)/12 near the center."""
import json
from data import *
from multiprocessing import get_context
def job(z):
    k,eps,N=z;key='%s|%g|%d'%z
    try:
        if k[:4]=='ref_' or k[:3] in('pow','log') or eps>.01: v=grid(k,N)
        else: c,ex=centre(k,eps);v=grid(k,N,c,eps,ex)
        h=L[k][1](v+1e-300);h=h*thr(v,h,1e-14)*(1-eps);C,K,kap,A,_=d(v,h,h);J=np.arange(N//25,N);a,b=[J[np.argmin(A[q,J])] for q in (23,24)]
        return dict(key=key,line=k,eps=eps,N=N,m=float(A[23,a]),vm=float(v[a]),E=float(A[24,b]),vE=float(v[b]),KE=float(K[b]),rho=float(A[0,J].max()))
    except Exception as e: return dict(key=key,error=repr(e)[:200])
if __name__=='__main__':
    v=np.linspace(0,3,1601);h=L['lead0'][1](v);h=h*thr(v,h)*.95;N=len(v);K=np.zeros(N);k1,f1,k2,f2=np.zeros((4,N));o=np.zeros(3)
    for i in range(1300):
        dn.rhs(v,h,K,i,N,k1,f1,o);e=v[1]
        if i%200==100: print('cone %.3f: rate/(h_v^2 (v-y)/12) at 8, 16, 32 cells'%v[i],[round(float(k1[i+m]/(((-3*h[i]+4*h[i+1]-h[i+2])/2/e)**2*m*e/12)),4) for m in (8,16,32)])
        dn.rhs(v,h+e*f1,K+e*k1,i+1,N,k2,f2,o);h[i+1:]+=e*(f1+f2)[i+1:]/2;K[i+1:]+=e*(k1+k2)[i+1:]/2
    F='order.jsonl';done={json.loads(l)['key'] for l in open(F)} if os.path.exists(F) else set()
    J=[(k,e,N) for N in (401,801) for e in (.5,.2,.05,.01,1e-3,1e-4,1e-6) for k in L if '%s|%g|%d'%(k,e,N) not in done]
    with get_context('fork').Pool(8) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
