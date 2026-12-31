"""Rays far outside the data: h(v) = const for v>=1, domain [0,40], labels v in [10,40]. Limit: v^2K -> F(y;s)=int_0^y C int g theta^2 dr dy'. Objective G/L0, G=1-w'^2/(2ww''), L0=int theta^2 dr/r on the first cone. Violation: G<0."""
import radv;from radv import *
def gridf(b,N):
    A=np.arcsinh;e={'step':3e-3,'last':.3,'cos':.3,'two':.05}[b];q=.3 if b=='last' else 0.;d=1e-3;c=.15;f=1-q-c
    # tail 1..40 in log; q: cluster at v=1
    g=lambda v:(A((v-1)/d)+A(1/d))/(A(39/d)+A(1/d))
    return mk(lambda v:f*A(v/e)/A(40/e)+q*g(v)+c*np.minimum(v,1.)*.9+c*.1*v/40,lambda v:f/A(40/e)/np.hypot(v,e)+q/(A(39/d)+A(1/d))/np.hypot(v-1,d)+c*.9*(v<1)+c*.1/40,N,40.)
def smooth(v):  # C2 clock: v for v<.9, ->const 1 for v>1
    t=np.clip((v-.8)/.4,0,1);return np.where(v<.8,v,.8+.4*(t-t**3+t**4/2))   # integral of 1-3t^2+2t^3
def ev(b,x,f,N,full=False):
    v,vp=gridf(b,N);h=prof(b,x,np.minimum(smooth(v),1.));h=h-h[0];h=h/np.ptp(h);s=thr(v,vp,h);H=np.array([s*f*h,s*f*h,0*v]);KK,SS,Kc,c=runK(v,vp,H,np.zeros((3,N)),False,True)
    if c!=-1: return 9.,()
    th=H[0]-np.r_[H[0,0],cumt(H[0],vp)[1:]/v[1:]];L0=cumt(th**2/np.r_[1,v[1:]],vp)[-1]
    w,w1,w2=jets(KK);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];M=(j>=i+8)&(i>=6)&(v[None]>10)&(j<N-2)&(v[i]<5)
    with np.errstate(all='ignore'): G=np.where(w2>0,1-w1**2/(2*w*w2),-5)/L0
    G=np.where(M,G,99.);k=np.unravel_index(np.argmin(G),G.shape);return float(G[k]),[float('%.4g'%q) for q in(v[2*k[0]],v[k[1]],w[k],L0,Kc[0].max())]
if __name__=='__main__':
    for sd in range(int(sys.argv[1]),int(sys.argv[2])):
        for b in ('step','last','cos','two'):
            f=(.6,.97,.999)[sd%3];g=np.random.default_rng(sd*7+1);x=g.normal(size=13);ob=lambda x:max(ev(b,x,f,N)[0] for N in (161,201));y=ob(x);st=.4
            for it in range(160):
                z=x+st*g.normal(size=13)*(g.random(13)<.5);u=ob(z)
                if u<y: x,y=z,u;st*=1.4
                else: st*=.93
                if st<.01: st=.3
            fi=[ev(b,x,f,N) for N in (201,401,801)];open('far.jsonl','a').write(json.dumps(dict(id=(b,f,sd),vals=fi,x=list(x)))+'\n');print((b,f,sd),[round(q[0],4) for q in fi],fi[-1][1],flush=True)
