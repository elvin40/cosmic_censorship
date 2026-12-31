"""NUMERICAL. h=qv (and the other profiles): largest ratio of the two-sphere criterion (T) over all cones before the first trapped sphere."""
from ref import *;from prof import P;from upper import S0,etac
import sys
for n in P:
    R,h,hp=P[n]
    for f in (1.0005,1.05,1.1,1.2,1.35,1.5,1.75,2,2.5,3):
        o=[]
        for N in (601,1201):
            v,vp=lin(R,N);A,E,C,T,last,nn=go(v,vp,S0[n]*f*h(v),store=2,trap=True);b=(0,)
            y=T[0] if np.isfinite(T[0]) else np.nan
            for i in range(0,(int(y) if y==y else last),max(2,2*(N//300))):
                k=i//2;st=(N-1)//200;r=A[k,1,0,i+st::st];m=A[k,3,0,i+st::st];l=A[k,0,0,i+st::st]+vp[0];g=(r>0)&np.isfinite(m)&(np.minimum.accumulate(l)>0);r=r[g];m=m[g]
                if len(r)<3: continue
                t=r[:,None]/r[None,:]
                with np.errstate(all='ignore'): Q=np.where((t<1)&(t>1/np.e),2*(m[None,:]-m[:,None])/r[None,:]/etac(t),0)
                j=np.unravel_index(np.nanargmax(Q),Q.shape)
                if Q[j]>b[0]: b=(Q[j],v[i],r[j[0]],r[j[1]])
            o.append((np.round(b,3).tolist(),round(float(v[int(y)]),3) if y==y else None))
        print(n,f,'[ratio,cone,r1,r2], first trapped cone',o,flush=True)
