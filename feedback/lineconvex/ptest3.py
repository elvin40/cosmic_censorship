"""Location and refinement of negative W_n at interior labels. Noise-robust size: W_n*sg*^(n-1)/W_1 at the threshold scale sg*=1, reported only at labels >=g cells from the diagonal."""
from ptest import *
R=[json.loads(l) for l in open('radv.jsonl')]
for b in ('last','cos','two'):
    for r in [r for r in R if r['id'][0]==b][:7]:
        o=[]
        for N in (241,481,961):
            v,vp=grid(b,N);h=prof(b,np.array(r['x']),v);h=(h-h[0])/np.ptp(h)
            if N==241: s=thr(v,vp,h,1e-6)
            W=coef(v,vp,h*s,9);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];y=v[i];M=(j>=i+10)&(i>=6)&(v[None]-y>.02*v[None])&(v[None]>.03);q=[]
            for n in (3,5,8):
                with np.errstate(all='ignore'): z=np.where(M,W[:,n]/W[:,1],9e9)
                k=np.unravel_index(np.argmin(z),z.shape);q.append(('%.2e'%z[k],round(float(v[2*k[0]]),4),round(float(v[k[1]]),4)))
            o.append(q)
        print(b,r['id'][3],o,flush=True)
