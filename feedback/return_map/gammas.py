"""Nonlinear order test at fixed (V,r): mass mu_C(t;s) and gamma(t;s)=int a_C dt for amplitudes s*h0. Counts decreases in s between neighboring amplitudes (both not trapped).
Bases: solution 1 at two phases, and random smooth profiles scaled to several sizes. usage gammas.py nx"""
from modes import *; from scipy.integrate import solve_ivp; import dss
nx=int(sys.argv[1]); o=dss.X(nx); rng=np.random.default_rng(3); T=np.linspace(0,1.7,18); s,H,_,_,hf=background('s1','a')
def run(h):
    def mu(y): b,g,gb=dss.geo(o,y[None]); return 1-gb[0,-1]/g[0,-1]
    ev=lambda t,y:mu(y[:-1])-.98; ev.terminal=True
    f=lambda t,y:np.r_[dss.rhs(o,y[None,:-1])[0],1/(1-mu(y[:-1]))-1]
    z=solve_ivp(f,(0,T[-1]),np.r_[h,0],method='LSODA',rtol=1e-8,atol=1e-10,t_eval=T,events=ev); return np.array([mu(y[:-1]) for y in z.y.T]),z.y[-1]
def test(name,h0,S):
    old=None; nm_=ng=n=0; wm=wg=0.
    for a in S:
        m,g=run(a*h0)
        if old is not None:
            k=min(len(m),len(old[0])); dm=m[1:k]-old[0][1:k]; dg=g[1:k]-old[1][1:k]; n+=k-1; nm_+=(dm<-1e-7).sum(); ng+=(dg<-1e-7).sum(); wm=min(wm,(dm/old[0][1:k]).min(initial=0)); wg=min(wg,(dg/old[1][1:k]).min(initial=0))
        old=(m,g)
    print('%-22s pairs %d  mass decreases %d (largest relative %.3f)  gamma decreases %d (largest relative %.4f)'%(name,n,nm_,wm,ng,wg),flush=True)
for ph in (0,.5): h=(hf(ph*H)-hf(ph*H)[0])@s.ev(o.x).T; test('solution 1 phase %.1f'%ph,h,[.3,.5,.6,.7,.8,.85,.9,.93,.96,.98,.99,1.,1.02,1.05])
for i in range(12):
    c=rng.normal(size=6)/np.arange(1,7)**.5; h=sum(c[j]*np.cos((j+1)*np.pi*o.x) for j in range(6)); h=(h-h[0])/np.ptp(h); test('random %d'%i,h,np.arange(.5,7,.5))
