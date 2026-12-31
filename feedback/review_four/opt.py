"""Minimal CMA-ES (rank-mu + rank-one). cma(f,x0,s0,gens,lam,seed) -> best x, best f"""
import numpy as np
def cma(f,x0,s,gens,lam=None,seed=0,stop=None):
    g=np.random.default_rng(seed);n=len(x0);lam=lam or 4+int(3*np.log(n));mu=lam//2;w=np.log(mu+.5)-np.log(np.arange(1,mu+1));w/=w.sum();me=1/(w**2).sum()
    cs=(me+2)/(n+me+5);ds=1+cs+2*max(0,np.sqrt((me-1)/(n+1))-1);cc=(4+me/n)/(n+4+2*me/n);c1=2/((n+1.3)**2+me);cm=min(1-c1,2*(me-2+1/me)/((n+2)**2+me));chi=np.sqrt(n)*(1-1/4/n+1/21/n/n)
    m=np.array(x0,float);C=np.eye(n);ps=np.zeros(n);pc=np.zeros(n);bx=m.copy();bf=f(m)
    for t in range(gens):
        D,B=np.linalg.eigh((C+C.T)/2);D=np.sqrt(np.maximum(D,1e-20));z=g.normal(size=(lam,n));y=(z*D)@B.T;X=m+s*y;F=np.array([f(x) for x in X]);F=np.where(np.isfinite(F),F,1e9);o=np.argsort(F)
        if F[o[0]]<bf: bf=F[o[0]];bx=X[o[0]].copy()
        if stop is not None and bf<stop: break
        yw=w@y[o[:mu]];m=m+s*yw;ps=(1-cs)*ps+np.sqrt(cs*(2-cs)*me)*(B@((B.T@yw)/D));hs=np.linalg.norm(ps)/np.sqrt(1-(1-cs)**(2*t+2))<(1.4+2/(n+1))*chi
        pc=(1-cc)*pc+hs*np.sqrt(cc*(2-cc)*me)*yw;C=(1-c1-cm)*C+c1*np.outer(pc,pc)+cm*(y[o[:mu]].T*w)@y[o[:mu]];s*=np.exp(min(1,(cs/ds)*(np.linalg.norm(ps)/chi-1)))
    return bx,bf
if __name__=='__main__':
    r=lambda x:sum(100*(x[1:]-x[:-1]**2)**2+(1-x[:-1])**2);print(cma(r,np.zeros(6),.5,600))
