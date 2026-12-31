"""Fourth-order form E1(f,h) of W=1-e^-K for two independent fields at INTERIOR labels (y,1): minimum of E1/(K2(f)K2(h)) by alternation (each half step an exact eigenproblem in a span of n bumps). E1 from amplitude s: (e^-K D_{sh}(f)-K2(f))/s^2."""
from adv import *
def run(y,N,seed,n=14,S=1e-3,s=.05,iters=12,F0=None):
    x,v=grid('ray',N,S);j=np.searchsorted(v,y);j=min(j,N-1);x0=x[j]
    G=(N-1);cs=np.r_[np.linspace(.02,1,n-4),x0-.02,x0+.02,x0+.3*(1-x0),x0+.7*(1-x0)];cs=np.sort(np.clip(cs,0,1.));w=np.maximum(np.gradient(cs),.02);X=np.array([np.exp(-((x-c)/b)**2) for c,b in zip(cs,w)]);li=np.array([j]);lj=np.array([N-1])
    B=mats(resp(v,0*X[:1],X,li,lj)[2],n)[0];e,U=np.linalg.eigh(B);k=e>1e-7*e[-1];V=U[:,k]/np.sqrt(e[k]);rng=np.random.default_rng(seed);best=9e9
    for t in range(4):
        c=V@rng.normal(size=k.sum());old=9e9
        for it in range(iters):
            c=c/np.sqrt(c@B@c);h=c@X;a=s/np.abs(h).max();_,K,kk=resp(v,a*h[None],X,li,lj);E=(np.exp(-K[0])*mats(kk,n)[0]-B)/a**2;l,Q=np.linalg.eigh(V.T@E@V);c=V@Q[:,0]
            if abs(l[0]-old)<1e-5: break
            old=l[0]
        if l[0]<best: best=l[0];bc=c.copy();bh=h.copy()
    return best,v[j],bc@X,bh,v
if __name__=='__main__':
    for y in (1.,.99,.97,.95,.9,.8,.6,.4,.2):
        print('y',y,' '.join('N=%d: %.4f (y=%.4f)'%((N,)+run(y,N,0)[:2]) for N in (161,321)),flush=True)
