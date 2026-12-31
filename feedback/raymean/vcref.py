"""The focusing ray V=v_c of the critical solution (reference code RK4). v_c from the labels of the extrema of the central field at threshold (geometric sequence), then K(v_c,v_c) as a function of eps=1-s/s*. Expected: K = p log(1/eps)+periodic, p = <a>*gamma = 0.386*0.374 = 0.144, period 3.4455/(2*0.374)=4.61 in log(1/eps)."""
import sys;sys.path[:0]=['../refcode'];from ref import *
import numpy as np
from vcf import F
from scipy.interpolate import CubicSpline as CS
def th(v,vp,f,a,b,it=60):
    ok=lambda s:go(v,vp,s*f)[4]>=len(v)-1
    for _ in range(it):
        c=(a+b)/2
        if c in(a,b): break
        a,b=(c,b) if ok(c) else (a,c)
    return a
for nm,(f,R,c,s0) in F.items():
    for N in (1601,2401):
        for it in range(4):
            v,vp=clus(R,N,c,2e-4,.8);g=f(v);s=th(v,vp,g,s0*.98,s0*1.02);C=go(v,vp,s*(1-1e-14)*g)[2];x=np.arange(0,N,2);p=CS(x,C[:,1]);e=p.derivative().roots(extrapolate=False);e=e[(e>4)&(e<N-5)];pe=p(e);z=[0]
            for i in range(1,len(e)):
                if abs(pe[i]-pe[z[-1]])>1.: z.append(i)
            y=CS(np.arange(N),v)(e[z]);a=[(y[i+2]*y[i]-y[i+1]**2)/(y[i+2]+y[i]-2*y[i+1]) for i in range(len(y)-2)];r=[(y[i+2]-y[i+1])/(y[i+1]-y[i]) for i in range(len(y)-2)]
            k=max(i for i in range(len(r)) if .25<r[i]<.45);c=a[k]
        print(nm,N,'extrema labels',np.round(y,5).tolist(),'ratios (expected 0.347)',np.round(r,3).tolist(),'v_c %.6f s* %.11f'%(c,s),flush=True)
        for dc in (0.,):
            j=int(np.argmin(abs(v[::2]-c)));o=[]
            for m in np.arange(4,45):
                e_=10**(-m/4.);A,E,C,T,l,n=go(v,vp,s*(1-e_)*np.vstack([g,g]))
                if l<len(v)-1: continue
                K=Klog(E,vp[::2]);o.append((np.log(1/e_),K[0,j],K[1,j]*e_,K[0].max()))
            o=np.array(o);X=o[:,0];w=2*np.pi*.374*2/3.4455
            for lo,hi in ((5,17),(5,24)):
                q=(X>lo)&(X<hi);M=np.c_[np.ones(q.sum()),X[q],np.cos(w*X[q]),np.sin(w*X[q])];b=np.linalg.lstsq(M,o[q,1],rcond=None)[0];print('   fit range eps %.0e..%.0e: p %.4f periodic amplitude %.4f rms %.1e, min over phase of dK/dlog(1/eps) %.4f'%(np.exp(-lo),np.exp(-hi),b[1],np.hypot(b[2],b[3]),np.sqrt(np.mean((M@b-o[q,1])**2)),b[1]-w*np.hypot(b[2],b[3])))
            print('   K',o[:,1].round(3).tolist(),'\n   kap*eps',o[:,2].round(3).tolist(),flush=True)
