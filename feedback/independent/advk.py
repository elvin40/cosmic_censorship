"""Target curvature kc: minimize lambda_min of D_{h,kc}(n) relative to K2(n)+|kc| K2(base) mean(n^2) over base (4 pulses, amplitude), labels, and n in span{1,e^{a phi},e^{-a phi}, 6 bumps}, a=sqrt|kc| (kc<0).
usage advk.py grid kc seed evals"""
from adv import *
from ct import respk,hof
class PK:
    def __init__(s,kind,N,kc,seed,S):
        s.x,s.v=grid(kind,N,S);s.F=1;s.kc=kc;g=np.random.default_rng(77+seed);c=np.sort(g.uniform(.02,1,6));w=g.uniform(.05,.25,6);s.bum=np.array([np.exp(-((s.x-a)/b)**2) for a,b in zip(c,w)])
        G=(N-1)//160;I=np.array([30,60,90,120,145,160]);p=[(i,j) for i in I for j in I if j>=i];s.li=np.array([a for a,b in p])*G;s.lj=np.array([b for a,b in p])*G
        s.dr=np.r_[0,np.diff(s.v)/2]+np.r_[np.diff(s.v)/2,0]
    H=Prob.H
    def ev(s,p):
        h=s.H(p);h=h/np.abs(h).max();x=1-10**(-2.7/(1+np.exp(-p[-1])));h=x*thr(s.v,h,24)*h;v=s.v;ph=np.r_[h[0,0],np.cumsum((h[0,1:]+h[0,:-1])/2*np.diff(v))/v[1:]];a=abs(s.kc)**.5
        T=[np.ones(len(v))]+([np.exp(a*(ph-ph.max())),np.exp(-a*(ph-ph.min()))] if s.kc<0 else [np.cos(a*ph),np.sin(a*ph)])+list(s.bum);X=[]
        for q,f in enumerate(T):
            fv=np.gradient(f,v,edge_order=2);X.append(f+v*fv)
        X=np.array(X);T=np.array(T);n=len(X);c,K,kk=respk(v,h,X,s.kc,s.li,s.lj)
        if c or not np.isfinite(kk).all(): return None
        z=0*h;B=mats(resp(v,z,X,s.li,s.lj)[2],n);b=resp(v,z,h,s.li,s.lj)[2][0];D=mats(kk,n);out=[];vec=[]
        for m in range(len(K)):
            j=s.lj[m];q=s.dr[:j+1]/v[j];M=B[m]+max(abs(s.kc),1e-3)*b[m]*(T[:,:j+1]*q)@T[:,:j+1].T;e,U=np.linalg.eigh(M);V=U/np.sqrt(np.maximum(e,1e-300));V=V[:,e>1e-6*e[-1]];E,Q=np.linalg.eigh(V.T@D[m]@V);out.append(E[0]);vec.append(V@Q[:,0])
        s.last=(h,X,T,vec,ph);return K,np.array(out),x
def ok(r):
    if r is None: return 50.
    m=(r[0]>.02)&(r[0]<2.5);return r[1][m].min() if m.any() else 50.
if __name__=='__main__':
    kind,kc,seed,ne=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);S={'center':1e-3,'ray':1e-2,'unif':1}[kind];P=PK(kind,161,kc,seed,S);rng=np.random.default_rng(seed);b=cma(lambda p:ok(P.ev(p)),rng.normal(size=13),.7,ne,rng);o=dict(key=[kind,kc,seed],best=b[0],p=list(b[1]),fine=[])
    for N in (321,641):
        Q=PK(kind,N,kc,seed,S);r=Q.ev(b[1])
        if r is None: o['fine'].append(None);continue
        i=np.where((r[0]>.02)&(r[0]<3),r[1],1e9).argmin();o['fine'].append(dict(N=N,val=ok(r),x=r[2],K=float(r[0][i]),label=[float(Q.v[Q.li[i]]),float(Q.v[Q.lj[i]])],phirange=float(np.ptp(Q.last[4]))))
    open('advk.jsonl','a').write(json.dumps(o)+'\n');print(o['key'],round(b[0],4),o['fine'],flush=True)
