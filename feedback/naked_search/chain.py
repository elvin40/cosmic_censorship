"""Chain of re-tunings: evolve, stop on a cone before the deviation from threshold matters, use h(r) on this cone as new data (domain R = 12 core radii), tune an amplitude factor 1+d again. -> chain.jsonl
Counts turning points of the central field (two per echo) and records the tuning interval that each further echo costs."""
import sys,json,time;import os;D_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D_)
import numpy as np
from scipy.interpolate import CubicSpline
from dn import *
G=lambda v,p:p*(v/.5)**2*np.exp(-((v-.8)/.25)**2)
def chain(fam,lo,hi,V,R,N,stages=9,drop=7.,out=None):
    f=fam;sc=1.; TA=[];PA=[];DA=[];rec=[]
    for s in range(stages):
        p,g,D,S,H=zoom(f,lo,hi,V,R=R,N=N,stages=4,e0=.02)
        fun=lambda v:f(v,p);r=go(fun,g);h=r[6]//2+1;q=r[0][:h,1];d=.5*np.log(q+1e-300);m=int(np.nanargmax(q))
        k=int(np.nonzero(d[:m+1]>D-drop)[0][0]) if s<stages-1 else m
        l=r[0][:h,0];dt=np.append(l[1:]+l[:-1],0.)/sc;TA+=list(dt[:k])+[0.];PA+=list(r[1][:k+1]);DA+=list(d[:k+1]+np.log(sc))
        rec.append(dict(stage=s,p=float(p),D=float(D+np.log(sc)),D_cone=float(d[k]+np.log(sc)),window=[float(hi-lo),abs(float(H[-1][2]-H[-2][2]))],err=float(np.nanmax(r[0][:k+1,2])),R=float(R),V=float(g[0][2*k])))
        print(rec[-1],[(round(x[3],2),x[4],round(x[5]/R,5)) for x in H],flush=True)
        if s==stages-1 or k<3: break
        q_=go(fun,g,snap=2*k);Y=q_[8];n=q_[9];i=2*k;v,vp=g;L=vp[i:n]+Y[0,i:n];o=np.zeros(n-i);cum(np.ascontiguousarray(L),o,0,n-i,0)
        core=np.exp(-d[k]);ok=np.concatenate([[True],np.diff(o)>0]);e=n-i if ok.all() else int(np.argmin(ok));sp=[CubicSpline(o[:e],Y[2+a,i:i+e]/L[:e]) for a in range(Y.shape[0]-2)]
        z=8/float(min(o[e-1],30*core));R=8.;sc*=z;f=(lambda sp,z:lambda v,p:p*np.stack([c(v/z) for c in sp]))(sp,z);lo,hi=.97,1.03;V=1.5
    TA,PA=np.array(TA),np.array(PA);return TA,PA,np.array(DA),rec
if __name__=='__main__':
    for N in (801,1601):
        t=time.time();T,P,D,rec=chain(G,.45,.55,2.15,8.,N);x=P[:,0]
        rem=np.cumsum(T[::-1])[::-1]                                     # proper time left until the last cone, summed from the end
        j=np.nonzero(np.diff(np.sign(np.diff(x)))!=0)[0]+1;keep=[]
        for a in j:                                                       # turning points of the central field; joints of stages give small spurious ones
            if abs(x[a])>2 and (not keep or x[a]*x[keep[-1]]<0): keep.append(a)
        Lr=np.log(rem[keep]);q=dict(test='chain',N=N,turning=len(keep),echoes=(len(keep)-1)/2,phi=[float(y) for y in x[keep]],half_period=[float(Lr[i]-Lr[i+1]) for i in range(len(keep)-1)],D_end=float(D.max()),stages=rec,t=time.time()-t)
        print({k:v for k,v in q.items() if k!='stages'});open(D_+'/chain.jsonl','a').write(json.dumps(q)+'\n')
