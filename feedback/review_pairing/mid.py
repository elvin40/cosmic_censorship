"""Midpoint tests on random pairs. Each job: two data (family, own threshold s*), then midpoints:
 far pairs at factors x1,x2 of own threshold; near pairs a=x1 h1, b=a+eps(h2-h1), both dispersing; pairs with opposite sign.
Recorded per midpoint: code of midpoint (0 = all rays arrive), over rays v>.05 with weak-field gap above 1e-6 of max:
 q2 omits the last 3 rays: K there does not converge when the critical ray lies between the last two rays (REVIEW_SCAN 3.12.3).
 q1=min gap(K)/gap(K2) (>=0: convex, >=1: K-K2 convex), q2=min gap(-e^-K)/gap(K2) (>=0: concave), ray and K. gap(F)=(F(a)+F(b))/2-F(m).
Also threshold factor of the midpoint of the two threshold data (needs >=1). Usage: mid.py N first last nproc -> mid.jsonl"""
from core import *;import os,json
from scipy.interpolate import CubicSpline as CS
from multiprocessing import get_context
import hsearch as HS
Z2,Z1=[(lambda z:dict(x=z['x'].copy(),h=z['h'].copy()))(np.load(FB+f)) for f in ('second/sol/second_grid.npz','examples/sol/threshold.npz')]  # read before fork
@nb.njit(cache=True,error_model='numpy')
def slc(v,h0,m):
    N=len(v);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);A=np.zeros((10,N));f=np.zeros(N)
    for i in range(m):
        cone(v,h,K,f,i,N,A,a,b);d=v[i+1]-v[i];hp=h+d*b;Kp=K+d*a;cone(v,hp,Kp,f,i+1,N,A,c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    cone(v,h,K,f,m,N,A,a,b);A[2,m]=0;return A[2,m:].copy(),h[m:].copy()
def rnd(g,v,fam):
    if fam=='pulses': return sum(g.normal()*np.exp(-((v-c)/w)**2) for c,w in zip(g.uniform(.03,1,4),g.uniform(.03,.2,4)))
    if fam=='shells': return g.choice([-1,1])*np.exp(-((v-10**g.uniform(-1.5,-.7))/10**g.uniform(-2.3,-1.6))**2)*g.uniform(.3,1.5)+g.choice([-1,1])*g.uniform(.1,1.2)*np.exp(-((v-g.uniform(.6,.95))/g.uniform(.03,.1))**2)
    if fam=='osc': return np.cos(g.uniform(10,60)*v+g.uniform(0,7))*np.exp(-((v-g.uniform(.1,.8))/g.uniform(.1,.5))**2)
    if fam=='brown': return CS(np.linspace(0,1,41),np.cumsum(g.normal(size=41)))(v)
    if fam=='zigzag': return np.interp(v,np.sort(np.r_[0,g.uniform(0,1,9),1]),g.normal(size=11))
    if fam in('rough','cos','logc','logV'): b=HS.base(fam,v);return g.normal(size=len(b))@b
    if fam=='echo1' or fam=='echo2':
        z=Z1 if fam=='echo1' else Z2;h=z['h'];k=g.integers(len(h));u=g.uniform(.3,1.);return CS(z['x'],h[k])(v*g.choice([1.,u]))+g.choice([0,.02,.1])*sum(g.normal()*np.cos(np.pi*j*v)/j for j in range(1,8))
    if fam=='late':                                   # cone late in a nearly critical evolution of two random pulses
        x=lin(500);h=rnd(g,x,'pulses');s=thr(x,h,1e-9);n=allK(x,h*s*1.001)[1];x=np.unique(np.r_[x,x[n-1]+.03*np.sinh(np.linspace(-6,6,500))/np.sinh(6)]).clip(0,1);x=np.unique(x);h=CS(lin(500),h)(x)
        s=thr(x,h,1e-9);n=allK(x,h*s*(1+1e-7))[1];vc=x[min(n,len(x)-1)];m=int(np.searchsorted(x,vc-vc*10**g.uniform(-2.5,-.7)));r,q=slc(x,h*s*(1-1e-7),m);jc=int(np.searchsorted(x,vc))-m;R=r[-1] if jc>=len(r)-2 else min(r[-1],r[jc]*g.uniform(1.02,4));return CS(r,q)(v*R)
FM=('pulses','shells','osc','brown','zigzag','rough','cos','logc','logV','echo1','echo2','late')
def job(a):
    sd,N=a;g=np.random.default_rng(sd);v=lin(N)
    try: f1,f2=g.choice(FM,2);h1,h2=[(lambda h:h*thr(v,h,1e-9))(rnd(g,v,f)) for f in (f1,f2)]
    except Exception as e: return dict(sd=sd,N=N,err=str(e)[:80])
    if g.random()<.5: h2=-h2
    j=slice(max(2,N//20),None);o=[]
    def test(nm,a,b):
        A,Bb,M=allK(v,a),allK(v,b),allK(v,(a+b)/2)
        if A[0] or Bb[0]: return
        if M[0]: o.append((nm,1,0,0,0,0));return
        d=(a-b)/2;t=1e-3/np.ptp(d);W=allK(v,t*d)[2]/t**2;q=np.where(W>1e-6*W.max(),1/np.maximum(W,1e-300),np.nan)[j];ga=((A[2]+Bb[2])/2-M[2])[j];gc=(np.exp(-M[2])-(np.exp(-A[2])+np.exp(-Bb[2]))/2)[j]
        q1=ga*q;q2=(gc*q)[:-3];i=int(np.nanargmin(q1));k=int(np.nanargmin(q2));o.append((nm,0,float(q1[i]),float(v[j][i]),float(q2[k]),float(v[j][k]),float(M[2].max())))
    T=thr(v,(h1+h2)/2,1e-9) if np.ptp(h1+h2)>1e-6 else 9.
    for x1,x2 in ((.6,.6),(.99,.99),(.9999,.9999),(.9999,.5)): test('far %g %g'%(x1,x2),x1*h1,x2*h2)
    for x1,e in ((.9,.05),(.99,.005),(.999,5e-4),(.9999,5e-5)): test('near %g'%x1,x1*h1+e*(h2-h1),x1*h1-e*(h2-h1))
    return dict(sd=sd,N=N,f=(str(f1),str(f2)),T=float(T),o=o)
if __name__=='__main__':
    N,a,b,n=map(int,sys.argv[1:5]);F='mid.jsonl';dn={(r['sd'],r['N']) for r in map(json.loads,open(F)) if 'err' not in r} if os.path.exists(F) else set()
    with get_context('fork').Pool(n) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,[(s,N) for s in range(a,b) if (s,N) not in dn]): fh.write(json.dumps(r)+'\n');fh.flush()
