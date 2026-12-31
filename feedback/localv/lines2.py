"""Steps 1 and 3: (V), (V1): w S''+S w''-S'w'>=0, sharp form G>=S/(v-y), on lines near threshold with ref.py. Profiles and directions of sqrts/near.py. d=direction; q=0: line through zero.
m1=V/(sum abs terms)/(w), m2=V1/(sum abs)/(w+S/(v-y)), Gn, Gw=1-w'^2/(2ww'') (convexity of sqrt w)."""
from data import *;import json,sys
from ev import fields
def prof(k):
    g=np.random.default_rng(k)
    if k==0: return lambda v:v*np.exp(-((v-.4)/.12)**2)
    if k==1: return lambda v:np.tanh((v-.35)/.05)
    c=g.normal(size=10)/np.arange(1,11)**.7;return lambda v:sum(a*np.cos(np.pi*(i+1)*v) for i,a in enumerate(c))
def dire(q,k):
    if q==0: return prof(k)
    g=np.random.default_rng(1000*k+q);c=g.normal(size=14)/np.arange(1,15)**.3;return lambda v:sum(a*np.cos(np.pi*(i+1)*v) for i,a in enumerate(c))
def arrives(v,vp,h):
    A,E,C,T,last,n=go(v,vp,h,jump=1e9);return last==len(v)-1 and np.nanmax(C[:,8])<.05 and np.isfinite(C[:,8]).all(),E
def thr(v,vp,h,n=45,hi=1.):
    while arrives(v,vp,hi*h)[0]: hi*=2
    lo=0.
    for _ in range(n):
        m=(lo+hi)/2
        if arrives(v,vp,m*h)[0]: lo=m
        else: hi=m
    return lo
def meas(w,S,v,g=8,i0=4):
    H,_,N=S.shape;i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];dv=v[None]-v[i];M=(j>=i+g)&(i>=i0)&(S[:,0]>1e-7*dv)&(w[:,0]>1e-7);o={}
    with np.errstate(all='ignore'):
        r=S[:,1]/S[:,0];H_=S[:,2]-S[:,1]*r/2;V=w[:,2]-r*w[:,1]+r*r*w[:,0]/2;a=abs(w[:,2])+abs(r*w[:,1])+r*r*w[:,0]/2;V1=S[:,0]*V+w[:,0]*H_;b=abs(w[:,0]*S[:,2])+abs(S[:,0]*w[:,2])+abs(S[:,1]*w[:,1])
        q=dict(V=V/a/w[:,0],V1=V1/b/(w[:,0]+S[:,0]/dv),Gn=H_/S[:,2]/(S[:,0]/dv),S2=np.sign(S[:,2]),Gw=1-w[:,1]**2/(2*w[:,0]*w[:,2]),w2=np.sign(w[:,2]),Gs=(1-w[:,1]**2/(2*w[:,0]*w[:,2]))/w[:,0])
    for k,z in q.items():
        z=np.where(M,z,np.inf);a=np.unravel_index(np.argmin(z),z.shape);o[k]=[float('%.5g'%z[a]),float('%.4g'%v[2*a[0]]),float('%.4g'%v[a[1]])]
    return o
if __name__=='__main__':
    F=open('lines2.jsonl','a')
    for k in map(int,sys.argv[1].split(',')):
        h=prof(k);v,vp=lin(1.,401);s=thr(v,vp,h(v)-h(v[0]),30);A,E,C,T,last,n=go(v,vp,s*(1-1e-6)*(h(v)-h(v[0])),jump=1e9);vc=v[np.argmax(-E[0]/1)*2] if False else v[::2][np.nanargmin(E[0]/vp[::2])]
        for N in (301,601):
            v,vp=clus(1.,N,vc,2e-4,.6);H=h(v)-h(v[:1]);s=thr(v,vp,H)
            for q in (0,1,2):
                D=dire(q,k)(v);D=D-D[0];D=D/np.ptp(D)*np.ptp(H)*s
                for e in (.5,.1,1e-2,1e-4,1e-6):
                    A,E,C,T,last,n=go(v,vp,np.array([s*(1-e)*H,D,0*v]),store=1,jump=1e9);w,S=fields(A[:,0],vp);r=dict(k=k,q=q,N=N,e=e,ok=bool(last==N-1),c=float('%.2g'%np.nanmax(C[:,8])),**meas(w,S,v));F.write(json.dumps(r)+'\n');F.flush()
