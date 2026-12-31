"""Complex amplitudes near the threshold: s = 1 + delta*exp(i*beta), beta=0 is the collapse side, beta=pi the dispersal side. max|K| over arrivals (inf = breakdown), control and pair, clustered grid. Then bisection of the smallest beta without breakdown.
Second part: collapse side, real s=1.1,1.3 : arrival K(y,y) against V-y, V=first singular ray."""
import numpy as np,ser,ev_lines as EL,dn
from plane import mx
from multiprocessing import get_context
def dat(k,N):
    R,f=EL.L()[k];v=np.linspace(0,R,801)
    for it in range(4):
        h=f(v+1e-300);t=EL.thr(v,h,1e-15);a=dn.run(v,h*t);c=v[np.nanargmax(a[2])];v=dn.grid(R,N,c,10.**-(2+.5*it),.75)
    h=f(v+1e-300);return v,h*EL.thr(v,h,1e-15),c
def job(a):
    k,N,d=a;v,h,c=dat(k,N);B=np.array([.01,.02,.05,.1,.2,.5,1.]);o=' '.join('%.2f'%mx(v,h,1+d*np.exp(1j*np.pi*b)) for b in B)
    lo,hi=0.,.5
    for _ in range(14):
        m=(lo+hi)/2
        if mx(v,h,1+d*np.exp(1j*np.pi*m))<30: hi=m
        else: lo=m
    return '%s N %d delta %.0e: max|K| at beta/pi=.01,.02,.05,.1,.2,.5,1: %s | breakdown below beta = %.4f pi'%(k,N,d,o,hi)
def coll(a):
    k,N,s=a;R,f=EL.L()[k];v=np.linspace(0,R,801);h=f(v+1e-300);t=EL.thr(v,h,1e-12)
    for it in range(6):
        h=f(v+1e-300);z=dn.run(v,h*t*s,1.1);i=z[1]-1;c=v[i];v=v if it==5 else dn.grid(R if it<1 else min(R,c*1.0+.0),N,c,10.**-(1.5+.5*it),.75)
        R=v[-1]
    x=c-v[:i];K=z[2][:i];w=np.array([10**-q for q in np.arange(.5,4,.5)]);y=np.interp(-w,-x,K);return '%s N %d s %.2f code %d V %.6f K(V-y=%s): %s local slopes %s'%(k,N,s,z[0],c,' '.join('%.0e'%q for q in w),' '.join('%.3f'%q for q in y),' '.join('%.3f'%q for q in np.diff(y)/np.log(10)/.5))
if __name__=='__main__':
    with get_context('fork').Pool(4) as P:
        for r in P.imap(job,[(k,N,d) for N in (300,600) for k in ('control','pair') for d in (1e-1,1e-2,1e-3,1e-4,1e-5)]): print(r,flush=True)
        for r in P.imap(coll,[(k,N,s) for N in (500,1000) for k in ('control','pair') for s in (1.1,1.3,1.8)]): print(r,flush=True)
