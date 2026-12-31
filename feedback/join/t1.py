# thresholds on [0,R] with rays clustered at the critical label; core pulse alone and core pulse + outer pulse
from lib import *
import time
res={}
for name,R,A2 in (('one',9.,0),('two',9.,None)):
    f=fam(name);c=2.35
    for N,eps in ((1201,.2),(1601,1e-2),(2401,1e-3)):
        lo,hi=1.2,1.6;t=time.time()
        for it in range(48):
            m=(lo+hi)/2;v,vp=ref.clus(R,N,c,eps)
            X,k=ref.first(vp,np.atleast_2d(m*f(v)))
            A,E,C,T,last,n=ref.run(vp,X,k,0,True,1e9,12)
            # core outcome: trapped sphere at radius < 0.3, or central label passes c+0.3 regularly
            i=min(last//2,C.shape[0]-1);u=v[last]
            core= np.isfinite(T[0]) and T[2]<.3
            if u>c+.3 and not core: lo=m
            else: hi=m
            j=np.nanargmax(np.abs(C[:i+1,9]/np.maximum(C[:i+1,0],1e-300)));cc=v[2*j]
        c=cc;print(name,N,eps,'s*',lo,hi,'critical label',c,'T',T,'t',round(time.time()-t,1),flush=True)
    res[name]=dict(R=R,s=(lo+hi)/2,c=c)
json.dump(res,open('t1.json','w'))
