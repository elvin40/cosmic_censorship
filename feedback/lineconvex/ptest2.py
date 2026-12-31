"""(P) at interior labels, stored radv minimizers: smallest W_n/W_1^n per family (all labels with W1>1e-6 max W1), two grids; for the family slow three grids."""
from ptest import *
R=[json.loads(l) for l in open('radv.jsonl')]
for b in ('last','cos','two','step','slow'):
    best={}
    for r in [r for r in R if r['id'][0]==b][:24]:
        a=[]
        for N in ((361,721,1441) if b=='slow' else (241,481)):
            v,vp=grid(b,N);h=prof(b,np.array(r['x']),v);h=(h-h[0])/np.ptp(h);W=coef(v,vp,h*thr(v,vp,h,1e-5));N_=len(v);i=np.arange(0,N_,2)[:,None];j=np.arange(N_)[None];M=(j>=i+10)&(i>=6)&(W[:,1]>1e-6*W[:,1].max());q=[]
            for n in range(2,13):
                with np.errstate(all='ignore'): z=np.where(M,W[:,n]/W[:,1]**n,1e99)
                q.append(float('%.3g'%z.min()))
            a.append(q)
        for n,p in enumerate(zip(*a),2):
            u=p[-1]
            if u<best.get(n,(9e99,))[0]: best[n]=(u,p,r['id'][3])
    print(b,{n:best[n][1] for n in best},flush=True)
