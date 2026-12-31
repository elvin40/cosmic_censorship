"""Asymptotic objective. kappa*e^(1-2g) = A + B cos(w x)+ C sin(w x) + D e^(1-2g) + E e^(g), x=log(1/e), w=2 pi g/3.4455 (field changes sign after half an echo, so the linear term in the core wave has twice the period of the quadratic one). Ratio q=(B^2+C^2)^.5/A: kappa changes sign infinitely often as e->0 iff A<0 or q>1. Quadratic part 2w kept too."""
import sys
from opt2 import *
g_=.374;w_=2*np.pi*g_/3.4455;MS=np.arange(5.,10.01,.5)
def fit(N,a,cap=2.5,ms=MS):
    t=table(N,a,ms)
    if t is None: return 9.,None
    q,o,k=t;e=10.**-ms;x=-np.log(e);o=o*(e**(1-2*g_)/10**(-.252*ms))[:,None]
    X=np.c_[np.ones_like(x),np.cos(w_*x),np.sin(w_*x),e**(1-2*g_),e**g_,np.cos(2*w_*x),np.sin(2*w_*x)]
    c,*_=np.linalg.lstsq(X,o,rcond=None);rs=np.abs(X@c-o).max(0)/np.abs(o).max(0);A=c[0];B=np.hypot(c[1],c[2]);M=(q>VC+.8)&(q<VC+2.6*Z)&(k.max(0)<cap)&(rs<.03);r=np.where(M,(A-B)/(np.abs(A)+B),9.);j=int(np.argmin(r))
    return float(r[j]),(float(q[j]-VC),float(k[-1][j]),float(A[j]),float(B[j]),float(rs[j]),float(o[:,j].min()))
if __name__=='__main__':
    sd=int(sys.argv[1]);g=np.random.default_rng(sd);N=501;t0=time.time();a=np.array(json.loads(sys.argv[4])) if len(sys.argv)>4 else g.choice([-1,1])*np.full(9,.35)+.1*g.normal(size=9);y=fit(N,a)[0]
    while y>=5: a*=.8;y=fit(N,a)[0]
    st=.15;n=0
    while time.time()-t0<float(sys.argv[2]):
        b=a+st*g.normal(size=9)*(g.random(9)<.5);u=fit(N,b)[0];n+=1
        if u<y: a,y=b,u;st*=1.5
        else: st*=.93
        if st<.003: st=.1
        if n%50==0: print(n,round(y,4),np.round(a,3).tolist(),flush=True)
    print('final',[(M,*fit(M,a)) for M in (501,1001,2001)]);open('opt3.jsonl','a').write(json.dumps(dict(sd=sd,Z=Z,a=a.tolist(),y=y))+'\n')
