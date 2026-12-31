"""Resolved gap between dispersal and trapping on lines s*h. A run is resolved if, on every cone before the stop with max mu>0.3, at least M cells lie between the center and the position of max mu.
s_R = largest resolved dispersing s, s_B = smallest resolved collapsing s (all runs farther from the grid threshold, up to 3 %, are resolved too). Codes: dn (label scheme), ev (central-time scheme with adaptive steps). gap.csv, resumed."""
import os,sys,csv;H=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('NUMBA_CACHE_DIR',H+'/cache')
sys.path[:0]=[H+'/../pairing',H+'/../review_scan',H+'/../scan']
import numpy as np,numba as nb,ev_lines as EL,convex,ev
from multiprocessing import get_context
@nb.njit(error_model='numpy')
def rhs(v,h,K,i,N,kd,F):
    lam=np.exp(-K[i]);r=I=L=J=Q=tp=qp=0.;gp=1.;lp=lam;hp=h[i];ec=lam;mm=0.;im=0;kd[i]=0.;F[i]=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;r+=dr;I+=dr*(h[j]+hp)/2;t=h[j]-I/r;q=t*t/r;L+=dr*(q+qp)/2;g=np.exp(L);J+=dr*(g+gp)/2
        Q+=dr*(t*t*g+tp*tp*gp)/2;kd[j]=ec*Q/(r*r);F[j]=kd[j]*t;m=1-J/r/g
        if not m<=mm: mm=m;im=j-i
        lp=l;hp=h[j];tp=t;qp=q;gp=g
    return mm,im
@nb.njit(error_model='numpy')
def dn(v,h0,muth=.995):
    N=len(v);h=h0.copy();K=np.zeros(N);k1=np.zeros(N);f1=np.zeros(N);k2=np.zeros(N);f2=np.zeros(N);c=N
    for i in range(N-1):
        m,im=rhs(v,h,K,i,N,k1,f1)
        if not np.isfinite(m): return 9,c
        if m>.3 and N-i>3: c=min(c,im)
        if m>=muth: return 1,c
        d=v[i+1]-v[i];m,im=rhs(v,h+d*f1,K+d*k1,i+1,N,k2,f2)
        if not np.isfinite(m): return 9,c
        for j in range(i+1,N): h[j]+=d*(f1[j]+f2[j])/2;K[j]+=d*(k1[j]+k2[j])/2
    return 0,c
src=open(H+'/../scan/ev.py').read();a=src.index('@nb.njit(cache=True',src.index('def geom'));b=src.index('def grid')
src=src[a:b].replace('cache=True,','').replace('def run','def ev2').replace('mm*r[im]/2','float(cm)').replace('pk=max(pk,mm)','pk=max(pk,mm); cm=min(cm,im+1) if mm>.3 and n>4 else cm').replace('u9=-1.','u9=-1.;cm=N')
exec(src,dict(np=np,nb=nb,geom=ev.geom),D:={});ev2=D['ev2']
def lines(k):
    if k<11: return list(EL.L().items())[k]
    if k<16: p=(.3,.8,1.05,1.2,1.5)[k-11];return 'power%.2f'%p,(2.,lambda r:np.abs(1-r*r)**p*np.exp(-(r/1.4)**6))
    if k<18: s=(1,-1)[k-16];return 'log%d'%s,(3.,lambda r:np.cos(6*np.log(np.hypot(r-1,1e-4))*s)*np.exp(-(r/1.8)**6)*(1 if s>0 else r))
    return 'rnd%d'%(k-18),(4.,lambda r:convex.rnd(np.random.default_rng(k-18),r))
def job(a):
    k,N,c,M=a;n,(R,f)=lines(k)
    if c=='dn': v=np.linspace(0,R,N+1);h=f(v+1e-300);run=lambda s:dn(v,s*h)
    else: v=ev.grid(R,N);h=f(v);run=lambda s:(lambda q:(q[0],int(q[4])))(ev2(v,s*h,.995))
    x=.03/np.abs(h).max()
    while run(x)[0]==0:x*=1.1
    lo,hi=x/1.1,x
    while hi-lo>2e-15*hi:
        m=(lo+hi)/2
        if m<=lo or m>=hi: break
        if run(m)[0]==0: lo=m
        else: hi=m
    E=10.**np.arange(-1.5,-13.6,-.1);o=[]
    for sg,want in ((-1,0),(1,1)):
        g=np.nan
        for e in E:
            q=run(lo*(1+sg*e))
            if q[0]!=want or q[1]<M: break
            g=e
        o.append(g)
    return [n,c,N,M,repr(lo),'%.4g'%o[0],'%.4g'%o[1],'%.4g'%sum(o)]
if __name__=='__main__':
    fn=H+'/gap.csv';done={tuple(q[:4]) for q in csv.reader(open(fn))} if os.path.exists(fn) else set();J=[]
    for N,c in ((500,'dn'),(500,'ev'),(1000,'dn'),(1000,'ev'),(2000,'dn'),(2000,'ev'),(4000,'dn')):
        for k in range(48):
            if (lines(k)[0],c,str(N),'20') not in done: J.append((k,N,c,20))
    with get_context('fork').Pool(int(sys.argv[1])) as P,open(fn,'a',newline='') as fh:
        w=csv.writer(fh)
        for q in P.imap_unordered(job,J): w.writerow(q);fh.flush()
