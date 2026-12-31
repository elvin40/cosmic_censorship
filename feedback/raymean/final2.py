"""As final.py, but K and kappa from the RK4 code ref.py and T (small, smooth integrand) from core.py. The direct ray integral of final.py has an O(dx^2) error that is not small relative to K^2 for weak rays."""
import sys;sys.path[:0]=['../refcode']
import adv,json;from core import *;import ref
for F in ('adv.jsonl','adv2.jsonl'):
    D=[json.loads(l) for l in open(F)]
    for x in sorted({d['x'] for d in D}):
        S=[d for d in D if d['x']==x];d=min(S,key=lambda d:d['fine'][1][0]);c=np.array(d['c']);w=np.linspace(0,1,641);b=lambda v:adv.basis(d['b'],v)@c-adv.basis(d['b'],np.zeros(1))[0]@c
        s=thr(w,b(w),30)*x;vj=round(d['fine'][0][1]*160)/160;o=[]
        for N in (321,641,1281):
            v,vp=ref.lin(1.,N);h=s*b(v);n,R,_=run(v,h);j=int(round(vj*(N-1)));K=ref.Klog(ref.go(v,vp,np.vstack([h,h]),store=0)[1],vp[::2])[:,j//2];k=K[0];T=R[2,j];o.append((round(float(margin(R)[j]),4),round(float((K[1]/2-k-T)/(k*(k+T))),4)))
        print(F,x,len(S),d['b'],vj,'K %.4g'%k,'(core, ref) at 321, 641, 1281:',o,flush=True)
