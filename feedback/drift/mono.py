"""Two-parameter search: line s*(h1+p*h2), s tuned to the threshold for each p. On the threshold: K_c(y) against L=-log(V-y).
Records the longest L-interval on which K_c is nondecreasing after the last point where V-y=0.5V, up to V-y=1e-3 V, and min slope. One json line per p, resumable."""
import sys,json,os;sys.path.insert(0,'../refcode')
from crit import *
g=lambda v,c,w:np.exp(-((v-c)/w)**2)
P={'pp':(5.2,lambda v:g(v,1,.3),lambda v:g(v,2.2,.5)),'pl':(5.,lambda v:-np.log((1.6-v)**2+.01)/2*g(v,1.2,.9),lambda v:g(v,.6,.25)),'sm':(5.,lambda v:v*np.exp(-v),lambda v:g(v,1.5,.3)),'sm12':(12.,lambda v:v*np.exp(-v),lambda v:g(v,1.5,.3)),'sm20':(20.,lambda v:v*np.exp(-v),lambda v:g(v,1.5,.3))}
nm,N=sys.argv[1],int(sys.argv[2]);R,f1,f2=P[nm];out='mono_%s_%d.jsonl'%(nm,N)
done={json.loads(l)['p'] for l in open(out)} if os.path.exists(out) else set()
for p in ([float(x) for x in sys.argv[3:]] or np.round(np.linspace(-1.5,1.5,31),3)):
    if p in done: continue
    f=lambda v:f1(v)+p*f2(v)
    try:
        c,G=cray(R,f);v,vp=G(1e-9)(N);h=f(v);t=thr(v,vp,h);A,E,C=go(v,vp,t*(1-1e-13)*h)[:3];K=Klog(E,vp[::2])[0];y=v[::2];j=int(np.argmax(K[:-2]));V=y[j]
        q=(y<V-1e-3*V)&(y>.5*V);L=-np.log(1-y[q]/V);k=K[q];S=np.gradient(k,L);b=(0,0,0);i=0
        for m in range(1,len(k)+1):
            if m==len(k) or k[m]<k[m-1]-1e-6:
                if L[m-1]-L[i]>b[0]: b=(L[m-1]-L[i],L[i],k[m-1]-k[i])
                i=m
        r=dict(p=float(p),thr=float(t),V=float(V),len=float(b[0]),start=float(b[1]),rise=float(b[2]),Smin=float(S.min()),Smax=float(S.max()),span=float(L[-1]-L[0]),err=float(np.nanmax(C[:j,3])))
    except Exception as e: r=dict(p=float(p),fail=repr(e)[:80])
    print(r,flush=True);open(out,'a').write(json.dumps(r)+'\n')
