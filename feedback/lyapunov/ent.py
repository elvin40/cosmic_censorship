"""Information-theoretic features of densities on the rescaled cone, in s=log x on the window [-L,0]. Densities (per ds): 'm': dm/ds ~ (1-mu) theta^2 x ; 't': theta^2."""
import numpy as np,os
L=12*np.log(2); s=np.linspace(-L,0,481); ds=s[1]-s[0]; W=np.full(481,ds); W[[0,-1]]/=2; x=np.exp(s); D=('m','t')
norm=lambda p:p/(p@W)
def dens(mu,th): return [norm((1-mu)*th**2*x+1e-14),norm(th**2+1e-14)]
KL=lambda p,q:float((p*np.log(p/q))@W); JS=lambda p,q:.5*KL(p,(p+q)/2)+.5*KL(q,(p+q)/2)
ON=['H (Shannon, dlog x)','H_2 (Renyi)','H_1/2 (Renyi)','H bands (dyadic)','Fisher','KL(p|dx)','KL(p|K=1/3)','KL(K=1/3|p)','JS(p,K=1/3)','KL(p|echo 1, best phase)','JS(p,echo 1, best phase)']+['share of band %d'%i for i in range(8)]; PN=['KL(p_t|p_{t-1})','KL(p_{t-1}|p_t)','JS(p_t,p_{t-1})']
EN=['[%s] %s'%(d,n) for d in D for n in ON]+['[%s] %s'%(d,n) for d in D for n in PN]
_r={}
def refs():
    if not _r and os.path.exists('refdens.npz'): z=np.load('refdens.npz'); _r.update({k:z[k] for k in z.files})
    return _r
def one(ps):
    r=refs(); o=[]; b=np.minimum((-s/np.log(2)).astype(int),11)
    for i,p in enumerate(ps):
        sh=np.array([(p*W)[b==j].sum() for j in range(12)]); k0=r['K0'][i]; E=r['E1'][:,i]; k=(p*np.log(p)*W).sum()-(np.log(E)@(p*W)); M=(E+p)/2; j=.5*((p*np.log(p/M))@W)+.5*((E*np.log(E/M))@W)
        o+=[-KL(p,np.ones_like(p)),-np.log((p*p)@W),2*np.log(np.sqrt(p)@W),-(sh*np.log(sh+1e-300)).sum(),(np.gradient(p,ds)**2/p)@W,KL(p,norm(x)),KL(p,k0),KL(k0,p),JS(p,k0),k.min(),j.min(),*sh[:8]]
    return o
def series(t,Ps):
    """Ps[time][density]; needs the state one unit of t earlier; nan before that"""
    Ps=np.array(Ps); o=[]
    for n in range(len(t)):
        e=[]
        for i in range(2):
            if t[n]-t[0]<1: e+=[np.nan]*3; continue
            m=np.searchsorted(t,t[n]-1); w=(t[m]-(t[n]-1))/(t[m]-t[m-1]); q=norm(np.exp((1-w)*np.log(Ps[m,i])+w*np.log(Ps[m-1,i]))); e+=[KL(Ps[n,i],q),KL(q,Ps[n,i]),JS(Ps[n,i],q)]
        o.append(one(Ps[n])+e)
    return np.array(o)
