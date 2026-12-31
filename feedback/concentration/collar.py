"""Self-similar naked cone, a=.65 (e=a/(1-a)=1.857), exterior = smooth self-similar exterior + A v^p or noise. Times at which each criterion holds on sigma<=.05, and time of the first trapped sphere.
Uses sweep/bg/noise of wcc/noise_cone.py. columns: t_AT = An-Tan form eta >= d/(1+d)(2+log1/d) for a pair on one cone; t_AW = leading focusing term exp((1+a)t) int_0^{exp(-t)} (dw)^2 dv >= 1 (An-Wu, their curve v=|u|, constant 1); SY = 2 int|theta| dsigma/3.848 over the collar (upper bound for Schoen-Yau with Rad<=length)"""
import sys,json;sys.path.insert(0,'../wcc');import numpy as np,numba as nb
import noise_cone as nc
@nb.njit
def crit(th,S,n0,a0):
    n=n0;a=np.zeros(n+1);a[0]=a0;s=np.zeros(n+1);R=0.;D=0.;T=0.
    for i in range(n):
        s[i+1]=S[i];d=s[i+1]-s[i];p=(1+a[i])*((th[i-1] if i else th[0])**2-a[i]);b=a[i]+d*p;a[i+1]=a[i]+d*(p+(1+b)*(th[i]**2-b))/2;T+=d*abs(th[i])
    for i in range(n):
        for j in range(i+1,n+1):
            d=np.expm1(s[j]-s[i])
            if d<=0: continue
            if d>=1: break
            e=a[j]/(1+a[j])-a[i]/(1+a[i])/(1+d);q=e/(d/(1+d)*(2+np.log(1/d)))
            if q>R: R=q;D=d
    return R,D,T
if __name__=='__main__':
    b=nc.bg();v=nc.v;vv=np.r_[0,v];out=open('collar.jsonl','a')
    for kind,p,A,sd in [('none',0,0,0)]+[('power',p,A,0) for p in (.2,.5,1.,1.5) for A in ((.3,1.) if p<1 else (1.,20.))]+[('noise',p,A,s) for p,A in((.2,1.),(.5,1.),(1.,1.),(1.5,20.)) for s in range(5)]:
        f=0*v if kind=='none' else A*v**p if kind=='power' else A*nc.noise(p,np.random.default_rng(sd))
        t,vh,h=nc.run(b+f,30,rec=1);c2=np.cumsum(np.diff(vv)*f*f);tA=tW=None;M=(0,0,0);sy=0;L=np.zeros(nc.n)
        for i,(tt,w,S) in enumerate(h):
            F=np.interp(np.exp(-tt),v,c2)*np.exp((1+nc.a0)*tt)
            if tW is None and F>=1: tW=tt
            n=int((S<=nc.SM).sum())
            if i%4==0 or i>len(h)-40:
                # lambda from S: dsigma=lambda dv/r
                r=np.exp(-tt)*np.exp(np.r_[0,S[:n]]);lam=np.diff(r)/np.diff(vv)[:n];th=w[:n]/lam
                q=crit(th,S,n,nc.a0);sy=max(sy,2*q[2]/3.8476)
                if q[0]>M[0]: M=(q[0],q[1],tt)
                if tA is None and q[0]>=1: tA=tt
        d=dict(kind=kind,p=p,A=A,seed=sd,t_trap=t,t_AT=tA,t_AW=tW,AT_max=[float(x) for x in M],SY_max=float(sy));out.write(json.dumps(d)+'\n');out.flush();print(d,flush=True)
