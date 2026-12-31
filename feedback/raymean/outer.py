"""Rays outside a core that is extremely close to its threshold: sign of kappa and margin of (G) as 1-s/s* -> 0. RK4 code ref.py, clustered grids."""
import sys;sys.path[:0]=['../refcode']
from core import *;import ref,json,os
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
def three(v,vp,h):
    A,E,C,T,l,n=ref.go(v,vp,np.vstack([h,h]),store=0)
    if l<len(v)-1: return None
    K=ref.Klog(E,vp[::2]);return K
def th(v,vp,f,it=60):
    ok=lambda s:ref.go(v,vp,s*f)[4]>=len(v)-1
    a=1/np.ptp(f)
    while not ok(a): a/=1.5
    b=a*1.3
    while ok(b): a=b;b*=1.3
    for _ in range(it):
        c=(a+b)/2
        if c in (a,b): break
        a,b=(c,b) if ok(c) else (a,c)
    return a
D={'pulse':lambda v:v*G(v,.5,.2),'pulse+ext':lambda v:v*G(v,.5,.2)+.1*G(v,1.8,.3),'pulse-ext':lambda v:v*G(v,.5,.2)-.1*G(v,1.8,.3),'osc':lambda v:np.sin(12*v)*G(v,.6,.25),'cosc':lambda v:G(v,.3,.15)+.1*np.sin(20*v)*G(v,1.8,.5)}
if __name__=='__main__':
    for nm,f in D.items():
        # locate the focusing ray: largest K just below threshold
        v,vp=ref.lin(3.,801);s=th(v,vp,f(v));K=three(v,vp,s*(1-1e-4)*f(v));c=v[::2][np.argmax(K[0])]
        for N in (1201,2401):
            v,vp=ref.clus(3.,N,c,2e-3,.6);s=th(v,vp,f(v));q=v[::2]
            for e in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6,1e-7):
                K=three(v,vp,s*(1-e)*f(v))
                if K is None: print(nm,N,e,'not regular');continue
                R=run(v,s*(1-e)*f(v),1.)[1][:,::2] if e>=1e-3 else None
                j=[np.argmin(abs(q-c*z)) for z in (1.02,1.1,1.3,1.6,2.,2.6) if c*z<3];o=[(round(float(q[i]),3),float('%.4g'%K[0,i]),float('%.4g'%(K[1,i]/2)),None if R is None else float('%.4g'%margin(R[:,i]))) for i in j]
                m=q>c*.3;r=K[1][m]/2/K[0][m];rec=[nm,N,e,round(float(c),3),float(K[0].max()),'min kap/2K %.4f at v=%.3f'%(r.min(),q[m][np.argmin(r)]),o];print(json.dumps(rec),flush=True);open('outer.jsonl','a').write(json.dumps(rec)+'\n')
