"""Taylor coefficients c_1..c_5 of w=1-lambda in sigma=s^2 (zero background, ref.py series) at all labels. Data normalized to threshold: h at s*=1, so sum c_n sigma^n has radius 1 at the first singular ray.
Reported: at arrival and at interior labels, min of c_n/c_1^n (weak-field normalization), and min of c_n itself over labels at least g cells from the center line."""
import sys;sys.path[:0]=['../refcode','../lineconvex','../localv'];import json,numpy as np
from ref import *
def wser(v,vp,h,n=5,store=1):
    H=np.zeros((2*n+1,len(v)));H[1]=h;A,E,C,T,l,na=go(v,vp,H,store=store,jump=1e9);assert l>=len(v)-1
    if store: return -(A[:,0,2::2]/vp)       # (cone, order, ray)
    return -(E[2::2]/vp[::2])
def thr(v,vp,h,it=40):
    ok=lambda s:go(v,vp,s*h)[4]>=len(v)-1
    a=1/np.ptp(h)
    while not ok(a): a/=1.4
    while ok(a*1.4): a*=1.4
    b=a*1.4
    for _ in range(it):
        c=(a+b)/2;a,b=(c,b) if ok(c) else (a,c)
    return a
def data():
    G=lambda v,c,w:np.exp(-((v-c)/w)**2);U=lambda N:lin(1.,N);o={}
    o['v']=(U,lambda v:v);o['v^3']=(U,lambda v:v**3);o['1-(1-v)^6']=(U,lambda v:1-(1-v)**6);o['1-(1-v)^12']=(U,lambda v:1-(1-v)**12)
    o['cos 4pi v']=(U,lambda v:np.cos(4*np.pi*v));o['sin 12v']=(U,lambda v:np.sin(12*v));o['pulse']=(U,lambda v:G(v,.4,.1));o['two pulses, opposite']=(U,lambda v:G(v,.25,.07)-.7*G(v,.7,.07));o['step']=(U,lambda v:np.tanh((v-.4)/.05))
    L=lambda e:(lambda N:clus(1.,N,1.,e,.6));o['log scales, last ray']=(L(3e-3),lambda v:np.sin(2*np.log(1-v+.02)));o['thin shell at last ray']=(L(1e-3),lambda v:G(v,.99,.004))
    e=6e-12;B=lambda N:clus(1.,N,0.,e,.75);o['slow core, 25 e-folds, and pulse (class P)']=(B,lambda v:.9*(.5*np.log1p((v/e)**2)-.5*np.log1p((v/1.7e-3)**2))+G(np.log(v+1e-300),np.log(.1),.3))
    from radv import grid,prof
    R=[json.loads(l) for l in open('../lineconvex/radv.jsonl')]
    for b in ('last','two','cos','step'):
        q=min((r for r in R if r['id'][0]==b),key=lambda r:r['vals'][2][0]);o['stored minimizer '+b]=((lambda N,b=b:grid(b,N)),(lambda v,b=b,x=np.array(q['x']):prof(b,x,v)))
    return o
if __name__=='__main__':
    n=5
    for nm,(gr,f) in data().items():
        res=[]
        for N in (241,481,961):
            v,vp=gr(N);h=f(v);h=h-h[0]
            if N==241: s=thr(v,vp,h)*1.;sc=s
            W=wser(v,vp,sc*h,n);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];M=(i>=6)&(j>=i+10*(N-1)//240)&(W[:,0]>1e-9);res.append([])
            for q in range(1,n):
                with np.errstate(all='ignore'): r=np.where(M,W[:,q]/W[:,0]**(q+1),np.inf)
                k=np.unravel_index(np.argmin(r),r.shape);res[-1].append((r[k],v[2*k[0]],v[k[1]]))
            E=wser(v,vp,sc*h,n,0);m=np.arange(E.shape[1])>=8*(N-1)//240;m&=E[0]>1e-9;ar=[np.min(np.where(m,E[q]/np.where(m,E[0],1)**(q+1),np.inf)) for q in range(1,n)]
            print('%-44s N %d  arrival '%(nm,N),' '.join('%.4g'%a for a in ar),'| interior',' '.join('%.4g(%.3g,%.3g)'%a for a in res[-1]),flush=True)
