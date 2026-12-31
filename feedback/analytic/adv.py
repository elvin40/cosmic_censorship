"""Search for a negative Taylor coefficient of W=1-exp(-K) (and K) in sigma at zero amplitude. Objective: min over rays and 2<=n<M of W_n/K_1^n (scale invariant in amplitude, rays with v>0.1R).
Random local search over 14 coefficients, several bases. Final data are evaluated again on finer grids. usage: adv.py evaluations"""
import numpy as np,sys,ser
from multiprocessing import get_context
M=11;R=3.
def B(kind,v):
    if kind==0: return [np.cos(np.pi*k*v/R) for k in range(1,15)]
    if kind==1: return [np.exp(-((v-c)/.12)**2) for c in np.linspace(0,R,14)]
    if kind==2: return [np.exp(-((v-c)/(.35*c))**2) for c in np.geomspace(.1,3,14)]
    return [np.tanh((v-c)/.05) for c in np.linspace(.1,2.9,14)]
def val(kind,x,N,full=False):
    v=np.linspace(0,R,N);h=np.tensordot(x,np.array(B(kind,v)),1);C,_=ser.run(v,ser.zero(v,h/np.abs(h).max(),M),True,N-1);W=-ser.expm(C);j=v>.1*R;n=np.arange(2,M)
    q=W[j][:,2:]/C[j][:,1:2]**n;p=C[j][:,2:]/C[j][:,1:2]**n;i=np.unravel_index(np.argmin(q),q.shape)
    return (q.min(),v[j][i[0]],i[1]+2,p.min(),q.min(0)) if full else q.min()
def job(a):
    kind,seed,E=a;g=np.random.default_rng(100*kind+seed);x=g.normal(size=14);f=val(kind,x,81);st=.5
    for e in range(E):
        y=x+st*g.normal(size=14)*(g.random(14)<.4);w=val(kind,y,81)
        if w<f: x,f=y,w;st=min(st*1.3,1)
        else: st=max(st*.97,.01)
    s='basis %d seed %d'%(kind,seed)
    for N in (81,161,321): r=val(kind,x,N,True);s+=' | N %d min W_n/K_1^n %.4g (v %.2f n %d) min K_n/K_1^n %.4g'%(N,*r[:4])
    return s+' | by n: '+' '.join('%.3g'%q for q in r[4])
if __name__=='__main__':
    with get_context('fork').Pool(6) as P:
        for r in P.imap(job,[(k,s,int(sys.argv[1])) for s in range(3) for k in range(4)]): print(r,flush=True)
