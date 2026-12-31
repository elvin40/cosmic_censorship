"""Adversarial search for (F-scalar) at second order in the added field: minimize over base H (F=1 or 2 fields, 4 pulses, many scales), amplitude fraction x of threshold, labels, and all f in a span of 8 bumps.
q = lambda_min(D_H, K2)*exp(-K)   [(F): q>=1;  sign: q>=0].  Targets: 'J' = (q-1)/K (K>.01), 'q' = q (K>.3).
usage: adv.py grid(center|ray|unif) F target seed evals  -> adv.jsonl (best params), final values on 2x and 4x grids"""
from mf import *
import sys,json,time,scipy.linalg as sl
def grid(kind,N,S):
    x=np.linspace(0,1,N)
    if kind=='unif': return x,x.copy()
    L=np.log(1/S);v=(np.exp(L*x)-1)/(np.exp(L)-1)
    return (x,v) if kind=='center' else (x,(1-v[::-1]))
class Prob:
    def __init__(s,kind,F,N,seed,S,n=8):
        s.x,s.v=grid(kind,N,S);s.F=F;s.n=n;g=np.random.default_rng(1000+seed);c=np.sort(g.uniform(.02,1,n));w=g.uniform(.04,.25,n);s.X=np.array([np.exp(-((s.x-a)/b)**2) for a,b in zip(c,w)])
        G=(N-1)//160;I=np.array([10,20,30,45,60,75,90,105,120,132,142,150,156,160]);p=[(i,j) for i in I for j in I if j>=i];s.li=np.array([a for a,b in p])*G;s.lj=np.array([b for a,b in p])*G
        B=mats(resp(s.v,np.zeros((F,N)),s.X,s.li,s.lj)[2],n);s.V=[]
        for b in B:
            e,U=np.linalg.eigh(b);e=np.maximum(e,1e-300);V=U/np.sqrt(e);V[:,e<1e-5*e[-1]]=0;s.V.append(V)
        s.V=np.array(s.V);s.bad=(np.abs(s.V).max(1)==0)
    def H(s,p):
        F=s.F;P=4;c=.5+.5*np.tanh(p[:P]);w=.03+.37/(1+np.exp(-p[P:2*P]));a=p[2*P:(2+F)*P].reshape(F,P);return a@np.exp(-((s.x-c[:,None])/w[:,None])**2)
    def ev(s,p,full=False):
        h=s.H(p);h=h/np.abs(h).max();x=1-10**(-2.7/(1+np.exp(-p[-1])));t=thr(s.v,h,24)
        c,K,kk=resp(s.v,x*t*h,s.X,s.li,s.lj)
        if c or not np.isfinite(kk).all(): return None
        A=np.einsum('mai,mab,mbj->mij',s.V,mats(kk,s.n),s.V)
        for m in range(len(A)): A[m][np.diag_indices(s.n)]+=1e9*s.bad[m]
        e=np.linalg.eigvalsh(A)[:,0]*np.exp(-K);return K,e,x
def obj(r,t):
    if r is None: return 50.
    K,e,x=r
    if t=='J': m=(K>.01)&(K<2.5);return ((e-1)/K)[m].min() if m.any() else 50.
    m=(K>.3)&(K<2.5);return e[m].min() if m.any() else 50-10*K.max()
def cma(f,x0,sg,evals,rng):
    n=len(x0);lam=4+int(3*np.log(n));mu=lam//2;w=np.log(mu+.5)-np.log(np.arange(1,mu+1));w/=w.sum();me=1/(w**2).sum();cc=(4+me/n)/(n+4+2*me/n);cs=(me+2)/(n+me+5);c1=2/((n+1.3)**2+me);cm=min(1-c1,2*(me-2+1/me)/((n+2)**2+me));ds=1+2*max(0,np.sqrt((me-1)/(n+1))-1)+cs;chi=np.sqrt(n)*(1-1/(4*n)+1/(21*n*n))
    m=x0.copy();C=np.eye(n);pc=np.zeros(n);ps=np.zeros(n);best=(np.inf,m);k=0
    while k<evals:
        e,U=np.linalg.eigh(C);e=np.sqrt(np.maximum(e,1e-14));Z=rng.normal(size=(lam,n));Y=Z*e@U.T;X=np.clip(m+sg*Y,-6,6);fs=np.array([f(x) for x in X]);k+=lam;o=np.argsort(fs)
        if fs[o[0]]<best[0]: best=(fs[o[0]],X[o[0]])
        y=w@Y[o[:mu]];m=np.clip(m+sg*y,-6,6);ps=(1-cs)*ps+np.sqrt(cs*(2-cs)*me)*(U@((U.T@y)/e));h=np.linalg.norm(ps)/np.sqrt(1-(1-cs)**(2*k/lam))<(1.4+2/(n+1))*chi
        pc=(1-cc)*pc+h*np.sqrt(cc*(2-cc)*me)*y;C=(1-c1-cm)*C+c1*np.outer(pc,pc)+cm*(Y[o[:mu]].T*w)@Y[o[:mu]];sg*=np.exp(cs/ds*(np.linalg.norm(ps)/chi-1))
        if sg<1e-3: break
    return best
if __name__=='__main__':
    kind,F,tg,seed,ne=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]);S={'center':1e-5,'ray':1e-4,'unif':1}[kind];key=[kind,F,tg,seed]
    try:
        if any(json.loads(l)['key']==key for l in open('adv.jsonl')): sys.exit()
    except FileNotFoundError: pass
    P=Prob(kind,F,161,seed,S);rng=np.random.default_rng(seed);n=8+4*F+1;t0=time.time();best=(np.inf,None)
    for r in range(2):
        b=cma(lambda p:obj(P.ev(p),tg),rng.normal(size=n)*1.,.7,ne//2,rng);best=min(best,b,key=lambda z:z[0])
    out=dict(key=key,best=best[0],p=list(best[1]),t=time.time()-t0,fine=[])
    for N in (321,641):
        Q=Prob(kind,F,N,seed,S);r=Q.ev(best[1])
        if r is None: out['fine'].append(None);continue
        K,e,x=r;m=(K>(.01 if tg=='J' else .3))&(K<(4 if N>400 else 3));z=((e-1)/K if tg=='J' else e)+1e9*~m;i=z.argmin();ms=K>1e-3;out['fine'].append(dict(N=N,val=float(z[i]),label=[float(Q.v[Q.li[i]]),float(Q.v[Q.lj[i]])],K=float(K[i]),q=float(e[i]),x=float(x),qmin=float(e[ms].min()),Kmax=float(K.max())))
    open('adv.jsonl','a').write(json.dumps(out)+'\n');print(key,round(best[0],4),[f and {k:(round(v,4) if isinstance(v,float) else v) for k,v in f.items()} for f in out['fine']],round(out['t']),flush=True)
