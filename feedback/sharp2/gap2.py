"""Resolved gap (method and dn code of sharp/gap.py, >=20 cells between center and max mu) on data built from the weak self-similar interiors: h=k-family on r<=1, exterior h(1)*exp(-((r-1)/.5)^2), convolved with a Gaussian of width w. Controls: control line. Uniform grids. Resumes from gap2.csv.
Local decay exponent of the gap per doubling is compared with lambda/(1-<a>)=4.36 of the known threshold solution and with the weak rate 2k^2/(1-k^2)."""
import os,sys,csv;H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,H+'/../sharp');os.environ.setdefault('NUMBA_CACHE_DIR',H+'/cache')
from lines2 import *
import gap as GP
from multiprocessing import get_context
def data(k2,w):
    f0=kfam(k2);h1=float(f0(np.array([1.]))[0]);f=lambda r:np.where(r<=1,f0(np.minimum(r,1.)),h1*np.exp(-((r-1)/.5)**2))
    if not w: return f
    u=np.linspace(-5,5,401);g=np.exp(-u*u);g/=g.sum();rr=np.linspace(0,3.2,32001);b=sum(gi*f(np.abs(rr+w*ui)) for gi,ui in zip(g,u));C=CubicSpline(rr,b);return C
def job(a):
    n,k2,w,N,M=a;R=2.2;v=np.linspace(0,R,N+1);h=data(k2,w)(v) if k2 else EL.L()['control'][1](v*3/2.2+1e-300)
    run=lambda s:GP.dn(v,s*h);x=.03/np.abs(h).max()
    while run(x)[0]==0:x*=1.1
    lo,hi=x/1.1,x
    while hi-lo>2e-15*hi:
        m=(lo+hi)/2
        if m<=lo or m>=hi:break
        if run(m)[0]==0:lo=m
        else:hi=m
    V=v[np.nanargmax(dn.run(v,lo*h)[2])];o=[]
    for sg,want in ((-1,0),(1,1)):
        g=np.nan
        for e in 10.**np.arange(-.6,-13.6,-.1):
            q=run(lo*(1+sg*e))
            if q[0]!=want or q[1]<M:break
            g=e
        o.append(g)
    return [n,N,repr(lo),'%.4f'%V,'%.3g'%o[0],'%.3g'%o[1],'%.3g'%sum(o)]
if __name__=='__main__':
    C=[('control',0,0)]+[('k%.2f_w%g'%(k,w),k,w) for k in (.05,.1,.2,.3) for w in (.1,.03,.01,.003)];fn=H+'/gap2.csv'
    done={tuple(q[:2]) for q in csv.reader(open(fn))} if os.path.exists(fn) else set();J=[(*c,N,20) for N in (500,1000,2000,4000) for c in C if (c[0],str(N)) not in done]
    with get_context('fork').Pool(8) as P,open(fn,'a',newline='') as fh:
        w=csv.writer(fh)
        for q in P.imap_unordered(job,J): w.writerow(q);fh.flush()
