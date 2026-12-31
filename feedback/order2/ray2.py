"""Test of kappa >= DK_ray[zeta] (ORDER2.md 7.2) with refcode/ref.py: smooth lines and the stored minimizers of the ratio in (E). All rays with K>1e-4."""
import sys;sys.path[:0]=['../refcode']
import numpy as np;from lines import *;import json,os
def ratio(v,vp,h):
    A,E,C,T,last,n=go(v,vp,np.vstack([h,h]),store=0);
    if last<len(v)-1: return None
    K=Klog(E,vp[::2]);A,_,_,_,_,_=go(v,vp,h,store=2);o=[]
    for q in range(20,K.shape[1],max(1,K.shape[1]//60)):
        j=2*q
        if K[0,q]<1e-4: continue
        c=np.arange(0,q+1);r=A[c,1,0,j];M=2*A[c,3,0,j];r=r[::-1].copy();M=M[::-1].copy();r[0]=0;M[0]=0
        rr=np.where(r>0,r,1);Nn=1-M/rr;dM=np.diff(M);w=1/(Nn*rr);w[0]=0
        lg=np.r_[0,np.cumsum(dM*(w[1:]+w[:-1])/2)];g=np.exp(lg);B=np.r_[0,np.cumsum(dM*(g[1:]+g[:-1])/2)];z=B/(Nn**2*rr**2*g);z[0]=0
        a=np.sum(np.diff(r)*(z[1:]+z[:-1])/2);k=K[1,q]
        o.append((k/2/a,v[j],K[0,q],k/2/(np.exp(K[0,q])-1),lg[-1]+np.log(1-M[-1]/r[-1])-K[0,q]))
    return np.array(o)
L=dict(B);L.update(chains());out='ray2.jsonl';done={tuple(json.loads(l)[:2]) for l in open(out)} if os.path.exists(out) else set()
for nm,l in L.items():
    f=l[1]
    try: s0=thr(lambda x:np.asarray(f(x)),lin(l[0],801)) if 0 else None
    except Exception: s0=None
    # threshold by bisection on 'all rays arrive'
    v,vp=lin(l[0],801);h=f(v)
    ok=lambda s:go(v,vp,s*h)[4]>=len(v)-1
    a=1/np.abs(h).max()
    while not ok(a): a/=1.5
    b=a
    while ok(b): b*=1.3
    a=b/1.3
    for _ in range(40):
        c=(a+b)/2
        if ok(c): a=c
        else: b=c
    for x in (.3,.9,.99,.999):
        if (nm,x) in done: continue
        res=[]
        for N in (801,1601):
            v2,vp2=lin(l[0],N);q=ratio(v2,vp2,x*a*f(v2));res.append(None if q is None or len(q)==0 else [float(t) for t in q[np.argmin(q[:,0])]]+[float(q[:,3].min()),float(abs(q[:,4]).max())])
        open(out,'a').write(json.dumps([nm,x,res])+'\n');print(nm,x,[None if q is None else np.round(q,4).tolist() for q in res],flush=True)
