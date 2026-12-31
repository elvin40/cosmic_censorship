"""Optimize the outer data so that kappa(V;s)=s d_s K(V,V) on the line s*h is negative near the core threshold. h = f0 + outer, outer = sum a_k*(1+tanh((log z-c_k)/w))/2, z=v-VC-.05."""
from slow import *;import json,os,time
Z=float(sys.argv[3]) if len(sys.argv)>3 else 100.;ck=np.linspace(np.log(.15),np.log(Z*.8),9)
def outer(v,a):
    z=np.maximum(v-VC-.05,1e-12);return sum(x*.5*(1+np.tanh((np.log(z)-c)/.45)) for x,c in zip(a,ck))
_g={};CAP=.7
def mk(N,R,e=1e-3,p=.42,q=.55):
    """p: uniform part of the cells on [0,3.3] (smoothed cut), q: arcsinh cluster at VC, rest uniform"""
    A=np.arcsinh;w=.15;n0=np.logaddexp(0,3.3/w)-np.logaddexp(0,(3.3-R)/w);n1=A((R-VC)/e)+A(VC/e)
    F=lambda v:p*(np.logaddexp(0,3.3/w)-np.logaddexp(0,(3.3-v)/w))/n0+q*(A((v-VC)/e)+A(VC/e))/n1+(1-p-q)*v/R
    dF=lambda v:p/w/(1+np.exp(np.minimum((v-3.3)/w,700)))/n0+q/n1/np.hypot(v-VC,e)+(1-p-q)/R
    x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.full(N,float(R))
    for _ in range(110): m=(lo+hi)/2;k=F(m)<x;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    v=hi;v[0]=0;v[-1]=R;return v,1/dF(v)/(N-1)
def corew(v,vp):
    m=np.searchsorted(v,3.45);m-=1-m%2;return th(v[:m],vp[:m],f0(v[:m]),1.09,1.16)
def G(N):
    if N not in _g:
        v,vp=mk(N,VC+3*Z);_g[N]=(v,vp,corew(v,vp))
    return _g[N]
def table(N,a,ms):
    v,vp,sc=G(N);q=v[::2];h=f0(v)+outer(v,a);o=[];ks=[]
    for m in ms:
        e=10**(-m);A,E,C,T,l,n=go(v,vp,sc*(1-e)*np.vstack([h,h]))
        if l<len(v)-1 or not np.nanmax(C[:,8])<.02: return None
        K=Klog(E,vp[::2]);o.append(K[1]*10**(-.252*m));ks.append(K[0])
    return q,np.array(o),np.array(ks)
def score(N,a,ms=np.arange(4.5,9.1,.65)):
    t=table(N,a,ms)
    if t is None: return 5.,None
    q,o,k=t;M=(q>VC+.8)&(q<VC+2.6*Z)&(k.max(0)<CAP);r=np.where(M,o.min(0)/np.abs(o).mean(0),9.);j=int(np.argmin(r));return float(r[j]),(float(q[j]-VC),float(k[-1][j]),o[:,j].tolist())
if __name__=='__main__':
    sd=int(sys.argv[1]);g=np.random.default_rng(sd);N=501;t0=time.time();a=g.choice([-1,1])*np.full(9,.35)+.1*g.normal(size=9);y=score(N,a)[0]
    while y>=5: a*=.8;y=score(N,a)[0]
    st=.15;n=0
    while time.time()-t0<float(sys.argv[2]):
        b=a+st*g.normal(size=9)*(g.random(9)<.5);u=score(N,b)[0];n+=1
        if u<y: a,y=b,u;st*=1.5
        else: st*=.93
        if st<.003: st=.1
        if n%60==0: print(n,round(y,4),np.round(a,3).tolist(),flush=True)
    print('final',[(M,*score(M,a)) for M in (501,1001,2001)]);open('opt2.jsonl','a').write(json.dumps(dict(sd=sd,Z=Z,a=a.tolist(),y=y))+'\n')
