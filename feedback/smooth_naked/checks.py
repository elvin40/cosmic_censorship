"""(1) rough continuations of the threshold cone data: amplitude c, harmonic 0 or 1, independence of the start s0; window in c. (2) integral identities. (3) Theorem 2 hypotheses on random periodic data. (4) interior coefficient of the k-family."""
from phase import *
import warnings; warnings.filterwarnings('ignore')
def hyp(seed):
    r=np.random.default_rng(seed); n=48; P=r.choice([.5,1,2,4])*P0; t=grid(n,P); A=10**r.uniform(-2.,-.4); u=sum(r.normal()*np.cos(2*np.pi*m*t/P+r.uniform(0,7))/m for m in (1,2)); u/=np.sqrt((u**2).mean()); k=min(r.uniform(.9,1.6)*A*A,.65)*(1 if r.random()<.6 else 0)+r.uniform(0,.65)*(0 if r.random()<.6 else 1); c=Cone(-k+A*u,P)
    ok=c.th.min()>=1 and c.B0.min()>=0 and c.ab<.5; w=ext(c,s0=1e-4,smax=20); Y=w[3]['Y']; q=w[3]
    return ok,w[0],k/c.ab,(np.diff(Y[3],axis=1)[:,(Y[0].max(0)<np.log(20))[1:]].min() if ok else 0.),(q['w'].min() if ok else 9)
if __name__=='__main__':
    c=Cone(choptuik(64),P0); amp=c.th.max()
    for h in (0,.5):
        for r in (.05,-.05): print('threshold cone data, rough amplitude',r,'harmonic',h,[(s0,)+tuple(np.round((lambda w:(w[2],w[3]['aFC'],(w[3]['thFC']**2).mean()))(ext(c,rough=r,harm=h,s0=s0)),6)) for s0 in (1e-4,1e-6,1e-8)],flush=True)
    def edge(b,a=0.):
        for _ in range(22):
            m=(a+b)/2
            if ext(c,rough=m)[0]=='naked':a=m
            else:b=m
        return a
    print('naked for constant rough coefficient between',edge(-8.),'and',edge(8.),'(units: theta = theta0 + c |x|^eps e^gamma)')
    w,s,mm,d=ext(c,store=True,rtol=1e-10,atol=1e-13); l=np.linspace(np.log(1e-5),np.log(25.),6001); Y=d['sol'](l).reshape(4,64,-1); a=np.expm1(Y[0]);ze=Y[1];W=np.exp(Y[2]);th=Y[3]; E=lambda f:np.trapezoid((f*W).mean(0)*np.exp(l),l)
    k=a+1; print('identities on the threshold exterior (E = integral of w dt ds / P): E[1-a]=%.6f (1) ; E[theta+zeta]=%.1e (<zeta>=0) ; 2E[a+theta zeta]=%.6f vs <a>_C+<a>_FC=%.6f ; 2E[a]=%.6f vs E[kappa(theta^2+zeta^2)+2 theta zeta]=%.6f'%(E(1-a),E(th+ze),2*E(a+th*ze),c.ab+d['aFC'],2*E(a),E(k*(th**2+ze**2)+2*th*ze)))
    c2=Cone(-.1+.5*np.sqrt(2)*np.cos(2*np.pi*c.t/P0),P0); w,s,mm,d=ext(c2,store=True,rtol=1e-10,atol=1e-13); Y=d['sol'](l).reshape(4,64,-1); a=np.expm1(Y[0]);ze=Y[1];W=np.exp(Y[2]);th=Y[3];k=a+1
    print('same, mean -0.1 plus cosine:',w,'E[1-a]=%.6f ; E[theta+zeta]=%.6f vs <zeta>=%.6f ; %.6f vs %.6f ; drift at end %.6f, <theta>_FC %.6f'%(E(1-a),E(th+ze),c2.ze.mean(),2*E(a+th*ze),c2.ab+d['aFC'],d['drift'],d['thFC'].mean()))
    with Pool(14) as p: R=p.map(hyp,range(3000),16)
    A=[r for r in R if r[0]]; print('Theorem 2 test: %d of 3000 random data satisfy the hypotheses; naked among them: %d; outcomes %s; min increment of theta in s %.1e; min w %.3f'%(len(A),sum(r[1]=='naked' for r in A),{o:sum(r[1]==o for r in A) for o in set(r[1] for r in A)},min(r[3] for r in A),min(r[4] for r in A)))
    N=[r for r in R if r[1]=='naked' ]; print('all naked: %d, largest |<zeta>|/<zeta^2> %.4f'%(len(N),max(r[2] for r in N)))
