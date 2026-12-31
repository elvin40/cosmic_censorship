"""Newton search at lam=0 in the class phi_c(U+P)=phi_c(U)+kap P with all harmonics (no sign symmetry), solver ../rising/gen.py. newt.py CLASS n0 n1 -> newt_CLASS.jsonl (resumable).
M: one period of solution i followed by one period of solution j (i,j in 1,2,3,drift; random sign and phase); H: half periods of two solutions; W: period doubled (or tripled) + random subharmonics; A: known solution + even harmonics and drift; V: window of phi_c from an evolution at 10^-q from threshold (q=1..13)"""
import sys,os,json,time,signal; sys.path.insert(0,'../rising'); 
from gen import *
K,nt=12,64; SG=G(K,nt,False); R='../rising/st/'
def ref(f): return np.array(json.load(open(R+f))[-1]['u'])
KN={1:(ref('ref_CT_37.json'),True),2:(ref('ref_L_21.json'),True),3:(ref('ref_HT_22.json'),True),4:(ref('ref_E_28.json'),False)}
def field(i):
    """central field of solution i as function of U, its period, drift per period"""
    u,alt=KN[i]; k=(len(u)-2)//2; T=np.exp(u[-1]); w=np.pi*np.arange(1,2*k,2) if alt else 2*np.pi*np.arange(1,k+1)
    return (lambda U:(lambda U:np.cos(np.outer(U/T,w))@u[:k]+np.sin(np.outer(U/T,w))@u[k:2*k]+u[-2]*U)(np.asarray(U,float))),T*(2 if alt else 1)
def fit(U,f):
    """Fourier fit on [U0,U0+P], drift removes the jump; ends smoothed by filter"""
    P=U[-1]-U[0]; t=(U-U[0])/P; kp=(f[-1]-f[0])/P; g=f-f[0]-kp*P*t; n=len(t)-1; c=np.fft.rfft(g[:-1])/n*2; c=c[1:K+1]*np.exp(-(np.arange(1,K+1)/K)**4); z=c*np.exp(-1j*np.angle(c[0])*np.arange(1,K+1)); return np.r_[z.real,-z.imag,kp,np.log(P)]
def start(cl,k):
    r=np.random.default_rng([k]+[ord(c) for c in cl]); ns=lambda a:a*(r.normal(size=K)+1j*r.normal(size=K))*np.exp(-.5*np.arange(K)); add=lambda u,z:u+np.r_[z.real,z.imag,0,0]
    if cl in 'MH':
        i,j=r.integers(1,5,2); f,P=field(i); g,Q=field(j); 
        if cl=='H': P,Q=P/2,Q/2
        a,b=r.uniform(0,1,2); s=r.choice([-1,1]); x=np.linspace(0,1,1025)
        F=np.r_[f(P*(x+a))-f([P*a]),(f([P*(1+a)])-f([P*a]))+s*(g(Q*(x[1:]+b))-g([Q*b]))]; U=np.r_[P*x,P+Q*x[1:]]; V=np.linspace(0,P+Q,2049); u=fit(V,np.interp(V,U,F)); m=(int(i),int(j)); u=add(u,ns(r.choice([0,.05,.2])))
    elif cl=='W':
        i=int(r.integers(1,5)); q=int(r.choice([2,2,3])); f,P=field(i); 
        if q*P>17: i=1; f,P=field(1)
        V=np.linspace(0,q*P,2049); u=add(fit(V,f(V)),ns(np.exp(r.uniform(np.log(.03),np.log(1.)))) ); m=(i,q)
    elif cl=='A':
        i=int(r.integers(1,5)); f,P=field(i); V=np.linspace(0,P,2049); u=add(fit(V,f(V)),ns(np.exp(r.uniform(np.log(.05),np.log(1.5))))); u[-2]+=r.normal()*.4; u[-1]+=r.normal()*.25; m=(i,)
    elif cl=='V':
        from census import data,thr,go,Klog,lin,clus,regular
        f,_=data(100000+k); RR=6.; lo=thr(f,RR)/1.01; hi=lo*1.02; q=r.uniform(1,13)
        ok=lambda s,N=1201:(lambda A:A[4]>=N-1)(go(*(lambda v,vp:(v,vp,s*f(v)))(*lin(RR,N))))
        while ok(hi): hi*=1.01
        while not ok(lo): lo/=1.01
        while hi-lo>10**-q*lo: 
            mm=(lo+hi)/2
            if ok(mm): lo=mm
            else: hi=mm
            if mm in(lo,hi) and hi-lo<3e-16*lo: break
        s=r.choice([lo,hi]); v,vp=lin(RR,1201); A,E,C,T,last,n=go(v,vp,s*f(v)); j=max(last//2,8); Kc=Klog(E,vp[::2])[0][:j]; pc=C[:j,1]; y=v[::2][:j]; fin=np.isfinite(Kc)&np.isfinite(pc); y,Kc,pc=y[fin],Kc[fin],pc[fin]
        u=np.r_[0,np.cumsum((np.exp(-Kc[1:])+np.exp(-Kc[:-1]))/2*np.diff(y))]; i=np.argmax(Kc) if s==lo else len(u)-1; us=u[i]+(u[i]-u[i-1])*2; U=-np.log(us-u[:i]); U0=r.uniform(U[0]+.3,U[-1]-1.5); P=min(np.exp(r.uniform(np.log(1.5),np.log(12))),U[-1]-U0); V=np.linspace(U0,U0+P,2049); u=fit(V,np.interp(V,U,pc[:i])); m=(float(q),float(U0),float(U[-1]))
    return u,m
def go_(cl,k,lim=240):
    o=dict(k=k); t=time.time(); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(lim)
    try:
        u,m=start(cl,k); o['m']=m; o['P0']=float(np.exp(u[-1])); u,tr,st=SG.newton(u,it=40,norm=k%2==1); q=SG.info(u); q.pop('rt'); o.update(st=st,q=q,u=u.tolist(),r0=tr[0][0] if tr else None)
    except TimeoutError: o['st']='time'
    except Exception as e: o['st']='fail '+repr(e)[:60]
    finally: signal.alarm(0)
    o['t']=round(time.time()-t); return o
if __name__=='__main__':
    cls=sys.argv[1]; n0,n1=int(sys.argv[2]),int(sys.argv[3])
    for k in range(n0,n1):
        for cl in cls:
            fn='newt_%s.jsonl'%cl; done={json.loads(l)['k'] for l in open(fn)} if os.path.exists(fn) else set()
            if k in done: continue
            o=go_(cl,k); open(fn,'a').write(json.dumps(o)+'\n'); q=o.get('q',{}); print(cl,k,o.get('m'),o['st'],{a:round(q[a],5) for a in ('c','P','am','kap') if a in q},o['t'],flush=True)
