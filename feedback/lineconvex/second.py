"""Second code (refcode/ref.py): (R) and (L) measures on the 5 smallest minimizers of radv.py per family, 721 rays."""
import cand;from radv import *;sys.path.insert(0,'<repo>/feedback/refcode');import ref
R=[json.loads(l) for l in open('radv.jsonl')]
for b in ('last','cos','two','step','slow'):
    for r in sorted((r for r in R if r['id'][0]==b),key=lambda r:r['vals'][-1][0])[:5]:
        f,wm=r['id'][1:3];N=721;v,vp=grid(b,N);h=prof(b,np.array(r['x']),v);h=(h-h[0])/np.ptp(h);s=thr(v,vp,h);H=np.array([s*f*h,s*f*h,0*v]);A,E,C,T,last,n=ref.go(v,vp,H,store=1,jump=1e9);KK=np.array([ref.Klog(a,vp) for a in A[:,0]])
        print(r['id'],'s4 %.4f'%r['vals'][-1][0],'ref %.4f'%meas(KK,v,wm)[0],'arrive',last==N-1,'c %.1e'%np.nanmax(C[:,8]),flush=True)
