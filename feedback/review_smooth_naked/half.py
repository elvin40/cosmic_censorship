"""<a> >= 1/2. (1) zero-mean cosine, convergence of the ray code and comparison with the author's march; (2) short-period map of naked (m,a0)."""
import os,sys; os.environ['OMP_NUM_THREADS']='1'; sys.path.insert(0,'../smooth_naked')
from core import *; from limit import avg; from multiprocessing import Pool; import ext as X
import warnings; warnings.filterwarnings('ignore')
def z(q):
    f,A2=q; n=96;P=f*P0;t=np.arange(n)*P/n;ze=(2*A2)**.5*np.cos(2*np.pi*t/P); o=[]
    for M in (8,12):
        c=series(ze,P,M)
        for kw in (dict(),dict(dt=.005,gap=.015),dict(dt=.0025,gap=.0075),dict(dt=.005,gap=.015,s0=pick(c,1e-10))): r=rays(c,**kw); o.append(r[0][0]+'%.4f'%r[3])
    w=march(c); return f,A2,'amax %.3f'%c['a'].max(),'cone mu %.4f'%(1-1/c['K'][0].max()),'author:',X.ext(X.Cone(ze,P))[0],'march:',w[0],'%.4f'%w[2],o
def g(q): return q,avg(*q)
if __name__=='__main__':
    with Pool(12) as p:
        for r in p.imap(z,[(f,A2) for f in (.25,.5,1,2) for A2 in (.45,.5,.55,.6,.65,.7,.75,.8)]): print(*r,flush=True)
        a0s=np.arange(.41,.9,.01)+.0013; ms=np.arange(.01,.95,.01); R=dict(p.imap_unordered(g,[(m,a) for a in a0s for m in ms if m<a**.5],16))
    print('short-period map: columns m=.01...; N naked, t trapped, w w=1')
    for a in a0s: print('%.4f'%a,''.join({'naked':'N','trapped':'t','w1':'w','fail':'?'}[R[(m,a)]] for m in ms if (m,a) in R))
    nk=[q for q in R if R[q]=='naked']; print('largest m naked',max(nk),'largest theta0 naked',max((m/a,m,a) for m,a in nk),'for a>1/2',max((m/a,m,a) for m,a in nk if a>.5),max(q for q in nk if q[1]>.5))
