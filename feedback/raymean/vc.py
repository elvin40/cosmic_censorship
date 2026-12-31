"""Three cases for the ray V: V<v_c (last ray fails first), V=v_c (focusing ray of the critical solution), V>v_c. Also a on the last ray at late cones for V<v_c."""
from core import *;from lastgeo import geo;import sys,json
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
F={'one pulse':lambda v:v*G(v,1.2,.35),'two opposite':lambda v:G(v,1.,.3)-.7*G(v,2.,.25)-G(0,1.,.3)+.7*G(0,2.,.25)}
def two(c,R,n,dl):
    m=int(n*np.log(1/dl));t=np.exp(-np.linspace(0,np.log(1/dl),m+1));L=c*(1-t);Rr=c+(R-c)*np.exp(-np.linspace(0,np.log((R-c)/c/dl),int(n*np.log((R-c)/c/dl))+1));return np.unique(np.r_[L,c,Rr])
def table(v,f,s,j,es):
    o=[]
    for e in es:
        N,R,pk=run(v,(1-e)*s*f(v),.9999)
        if N<len(v): continue
        i=j if j is not None else -1;K,k,T=R[:,i];o.append((e,K,k*e,2*k*np.exp(-2*K),R[0].max(),k/2-K-T,k/2-np.expm1(K)-T))
    return np.array(o)
es=10**-np.arange(1,9.1,.5)
for nm,f in F.items():
    c={'one pulse':1.297,'two opposite':2.3}[nm]
    for it in range(4):
        R=2.*c;v=two(c,R,30,1e-4*10**(-it));s=thr(v,f(v),48);N,Q,_=run(v,(1-1e-8)*s*f(v),.9999);c0=c;c=v[Q[0][:N-1].argmax()]
        print(nm,'iteration',it,'rays',len(v),'v_c',c,'s*',s,'max K',Q[0].max(),flush=True)
    for n in (30,60):
        v=two(c,2*c,n,1e-6);s=thr(v,f(v),48);j=int(np.argmin(abs(v-c)));o=table(v,f,s,j,es)
        print(nm,'V=v_c n',n,'s* %.8f'%s,'K',o[:,1].round(3).tolist(),'kap*eps',o[:,2].round(3).tolist(),'gap',['%.3g'%t for t in o[:,5]],'strong',['%.3g'%t for t in o[:,6]],flush=True)
    j=int(np.argmin(abs(v-1.3*c)));o=table(v,f,s,j,es);print(nm,'V=1.3 v_c','K',o[:,1].round(4).tolist(),'kap*eps',['%.3g'%t for t in o[:,2]],'gap',['%.3g'%t for t in o[:,5]],flush=True)
    for q in (.8,.95,.99,.999):
        v=q*c*geo(40,1e-9);s1=thr(v,f(v),48);o=table(v,f,s1,None,es);print(nm,'V/v_c',q,'s*(V)/s_c-1 %.3e'%(s1/s-1),'K',o[:,1].round(3).tolist(),'kap*eps',o[:,2].round(3).tolist(),'G',o[:,3].round(4).tolist(),flush=True)
