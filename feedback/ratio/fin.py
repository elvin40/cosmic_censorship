"""Finite steps (task 1) and midpoint gap of the rate (task 4). fin.jsonl, skip-if-done.
step: rate(s_b)-rate(s_a). mid: rate(a)+rate(b)-2 rate((a+b)/2) for two different data, each at x times its own threshold. amp: the same for three amplitudes 1-3e,1-2e,1-e on one line."""
import json
from data import *
from multiprocessing import get_context
MID=['control','rand0','rand1','rand2','rand3','lead0','lead1','lead2','osc12','ker_0.05_1_1.5','ker_0.2_-1_1.5','echo1','echo6']
def job(z):
    key='|'.join(map(str,z));t=z[0]
    try:
        N=z[-1]
        if t=='mid':
            _,a,b,sg,x,N=z;v=dn.grid(3.,N,0.,.3,.5);A,B=[(lambda h:h*thr(v,h)*x)(L[k][1](v+1e-300)) for k in (a,b)];B=sg*B;H=np.array([A,(A+B)/2,B]);w=np.array([1.,-2.,1.])
        else:
            _,k,p,q,N=z;e=1-q;v=grid(k,N) if e>.02 or k[:3] in('pow','log') else (lambda c:grid(k,N,c[0],e,c[1]))(centre(k,e));h=L[k][1](v+1e-300);h=h*thr(v,h)
            if t=='step': H=np.array([p*h,q*h]);w=np.array([-1.,1.])
            else: H=np.array([(1-3*e)*h,(1-2*e)*h,(1-e)*h]);w=np.array([1.,-2.,1.])
        C,E,rho,iy,neg=fin(v,H,w);J=np.arange(N//12,N);j=J[np.argmax(rho[J])];K=dn.run(v,H[-1])[2];i=int(iy[j]);b=np.arange(N//12,max(int(np.nanargmax(K)),N//12)+1)
        return dict(key=key,t=t,z=z,code=C,rho=float(rho[j]),v=float(v[j]),y=float(v[i]),end=float(E[j]),endmin=float(E[J].min()/np.abs(E).max()),neg=float(neg),vK=float(v[np.nanargmax(K)]),rhob=float(rho[b].max()),K=float(K[j]))
    except Exception as x: return dict(key=key,error=repr(x)[:200])
if __name__=='__main__':
    F='fin.jsonl';done={json.loads(l)['key'] for l in open(F)} if os.path.exists(F) else set()
    S=['lead0','lead1','lead2','control','pair','far','inner','rand0','rand1','rand2','osc12','ker_0.05_1_1.5','ker_0.2_-1_1.5','far_9_0.4_0.1','dbl0_-0.001','dbl0_0.001','dbl3_-0.001','echo0','echo1','echo6','fam1.9444_1.8322','rough0','rough2','pow0.7','log']
    J=[('step',k,p,q,N) for N in (401,801) for p,q in ((.6,.8),(.8,.9),(.9,.95),(.98,.995),(.995,.999),(.999,.9999)) for k in S]+[('amp',k,0,1-e,N) for N in (401,801) for e in (.2,.05,1e-2,1e-3,1e-4) for k in S]+[('mid',a,b,sg,x,N) for N in (301,601) for x in (.5,.9,.99) for i,a in enumerate(MID) for b in MID[:i] for sg in (1,-1)]
    with get_context('fork').Pool(6) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,[z for z in J if '|'.join(map(str,z)) not in done]): fh.write(json.dumps(r)+'\n');fh.flush()
