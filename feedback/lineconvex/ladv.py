"""Search against (L): log w convex in log s, w=1-lambda. Objective Lg=((w''s^2+w's)w-(w's)^2)/w^3 (weak limit 4W4/W2^2), larger of two grids. Then recomputation with refcode/ref.py."""
import radv;from radv import *
def meas(KK,v,wmin,g=8,i0=6):
    w,w1,w2=jets(KK);N=len(v);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];M=(j>=i+g)&(j<N-2)&(i>=i0)&(w>wmin)
    with np.errstate(all='ignore'): G=np.where(M,((w2+w1)*w-w1**2)/w**3,99.)
    k=np.unravel_index(np.argmin(G),G.shape);return float(G[k]),[float('%.4g'%q) for q in(v[2*k[0]],v[k[1]],w[k])]
radv.meas=meas
def second(b,x,f,N,wmin):
    sys.path.insert(0,'<repo>/feedback/refcode');import ref
    v,vp=grid(b,N);h=prof(b,x,v);h=(h-h[0])/np.ptp(h);s=thr(v,vp,h);H=np.array([s*f*h,s*f*h,0*v]);A,E,C,T,last,n=ref.go(v,vp,H,store=1,jump=1e9)
    KK=np.array([ref.Klog(a,vp) for a in A[:,0]]);return meas(KK,v,wmin)+(last==N-1,float('%.1e'%np.nanmax(C[:,8])))
if __name__=='__main__':
    for sd in range(int(sys.argv[1]),int(sys.argv[2])):
        for b in ('slow','step','last','cos','two'):
            f=(.6,.97,.999)[sd%3];wm=(.1,.3)[(sd//3)%2];g=np.random.default_rng(sd*11+5);x=g.normal(size=13)*(np.r_[1,1.5*np.ones(8),np.ones(4)] if b=='slow' else 1)
            ob=lambda x:max(ev(b,x,f,N,wm)[0] for N in (141,181));y=ob(x);st=.4
            for it in range(160):
                z=x+st*g.normal(size=13)*(g.random(13)<.5);u=ob(z)
                if u<y: x,y=z,u;st*=1.4
                else: st*=.93
                if st<.01: st=.3
            fi=[ev(b,x,f,N,wm) for N in (181,361,721)];s2=second(b,x,f,721,wm);open('ladv.jsonl','a').write(json.dumps(dict(id=(b,f,wm,sd),vals=fi,second=[str(q) for q in s2],x=list(x)))+'\n');print((b,f,wm,sd),[round(q[0],4) for q in fi],fi[-1][1],'| ref.py',s2,flush=True)
