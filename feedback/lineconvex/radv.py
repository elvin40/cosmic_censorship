"""Search for a violation of (R): sqrt(1-lambda) convex in s at each label (y,v), data s*h, s=f*threshold. Gs=(1-w'^2/(2ww''))/w; (R) <=> w''>=0 and Gs>=0. Weak limit 3W4/W2^2.
Objective = larger of the values on two grids (guard against grid errors). Free: 13 profile coefficients. Families: slow (core over 30 e-folds + 4 pulses), step (steps on all log scales, ray far outside allowed), last (log scales at the last ray), cos, two (core pulse at .1 and outer pulses)."""
import sys,json,os,numpy as np
from s4k import runK
from cr import cumt
def mk(F,dF,N,R=1.):
    x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.full(N,R)
    for _ in range(200): m=(lo+hi)/2;k=F(m)<x;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    v=hi;v[0]=0;v[-1]=R;return v,1/dF(v)/(N-1)
def grid(b,N):
    A=np.arcsinh
    if b=='slow': e,f,g=np.exp(-32.),.45,.45;s=np.exp(-8.)
    elif b=='step': e,f,g=3e-4,.7,0;s=1
    elif b=='last': e,f,g=1,0.,0;s=1
    elif b=='two': e,f,g=3e-2,.4,0;s=1
    else: e,f,g=1,0.,0;s=1
    q=.6 if b=='last' else 0.;d=1e-4;c=1-f-g-q
    return mk(lambda v:f*A(v/e)/A(1/e)+g*A(v/s)/A(1/s)+c*v+q*(1-A((1-v)/d)/A(1/d)),lambda v:f/A(1/e)/np.hypot(v,e)+g/A(1/s)/np.hypot(v,s)+c+q/A(1/d)/np.hypot(1-v,d),N)
def prof(b,x,v):
    l=np.log(np.maximum(v,1e-300))
    if b=='slow':
        e=np.exp(-30.);a=np.exp(-7.);h=x[0]*(.5*(np.log1p((v/e)**2)-np.log1p((v/a)**2))+v*v/(v*v+e*e)*a*a/(v*v+a*a))
        for q in range(4):
            c=-7/(1+np.exp(-x[1+q]));s=.25+1/(1+np.exp(-x[5+q]));z=(l-c)/s;from scipy.special import erf
            h=h+x[9+q]*(s*np.sqrt(np.pi)/2*(1+erf(z))+np.exp(-z*z))
        return h
    if b=='step': return sum(a*v**4/(v**4+np.exp(4*c)) for a,c in zip(x,np.linspace(-6,-.2,13)))
    if b=='last': l=np.log(1-v+3e-4);return sum(a*np.tanh((l-c)/.45) for a,c in zip(x,np.linspace(-7.5,-.3,13)))
    if b=='cos': return sum(a*np.cos(np.pi*(k+1)*v) for k,a in enumerate(x))
    return 2*np.exp(-((v-.1)/.05)**2)+x[12]*np.exp(-((v-.2)/.04)**2)+sum(a*np.exp(-((v-c)/.06)**2) for a,c in zip(x[:12],np.linspace(.25,.97,12)))
def fin(v,vp,h): return runK(v,vp,h[None],np.zeros((1,len(v))),False,False)[3]==-1
def thr(v,vp,h,tol=1e-7):
    a=.5;up=fin(v,vp,a*h)
    while fin(v,vp,a*h)==up: a*=1.6 if up else 1/1.6
    lo,hi=(a/1.6,a) if up else (a,a*1.6)
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if fin(v,vp,m*h): lo=m
        else: hi=m
    return lo
def jets(KK):
    K0,K1,K2=KK[:,0],KK[:,1],2*KK[:,2];L=np.exp(-K0);return -np.expm1(-K0),L*K1,L*(K2-K1**2)
def meas(KK,v,wmin,g=8,i0=6):
    w,w1,w2=jets(KK);N=len(v);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None]
    M=(j>=i+g)&(j<N-2)&(i>=i0)&(w>wmin)
    with np.errstate(all='ignore'): G=np.where(w2>0,(1-w1**2/(2*w*w2)),-abs(w2)*0-5)/w
    G=np.where(M,G,99.);k=np.unravel_index(np.argmin(G),G.shape);return float(G[k]),[float('%.4g'%q) for q in(v[2*k[0]],v[k[1]],w[k],G[:, :].min())]
def ev(b,x,f,N,wmin,full=False):
    v,vp=grid(b,N);h=prof(b,x,v);h=h-h[0];h=h/np.ptp(h);s=thr(v,vp,h);H=np.array([s*f*h,s*f*h,0*v]);KK,_,Kc,c=runK(v,vp,H,np.zeros((3,N)),False,True)
    if c!=-1: return 9.,()
    r=meas(KK,v,wmin);return (r+(float(s),KK,v,vp,H)) if full else r
if __name__=='__main__':
    F='radv.jsonl';done={tuple(json.loads(l)['id']) for l in open(F)} if os.path.exists(F) else set()
    for sd in range(int(sys.argv[1]),int(sys.argv[2])):
        for b in ('slow','step','last','cos','two'):
            f=(.6,.97,.999)[sd%3];wm=(1e-6,.1)[(sd//3)%2];id_=(b,f,wm,sd)
            if id_ in done: continue
            g=np.random.default_rng(sd*7+1);x=g.normal(size=13)*(np.r_[1,1.5*np.ones(8),np.ones(4)] if b=='slow' else 1)
            ob=lambda x:max(ev(b,x,f,N,wm)[0] for N in (141,181))
            y=ob(x);st=.4
            for it in range(160):
                z=x+st*g.normal(size=13)*(g.random(13)<.5);u=ob(z)
                if u<y: x,y=z,u;st*=1.4
                else: st*=.93
                if st<.01: st=.3
            fi=[ev(b,x,f,N,wm) for N in (181,361,721)]
            open(F,'a').write(json.dumps(dict(id=id_,vals=fi,x=list(x)))+'\n');print(id_,[round(q[0],4) for q in fi],fi[-1][1],flush=True)
