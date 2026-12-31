"""Axisymmetric marginal-section equation on S^2: phi=-log R, Lap phi+1=(M/2)e^phi. Tests of IDEAS_ASTRA 5.1-5.3."""
import numpy as np
n=1200;x=np.linspace(0,np.pi,n+1);h=x[1]-x[0];c=(x[1:]+x[:-1])/2     # colatitude cells
vol=np.cos(x[:-1])-np.cos(x[1:]);s=np.sin(x[1:-1])/h
Lap=np.zeros((n,n));i=np.arange(n-1);Lap[i,i]-=s;Lap[i,i+1]+=s;Lap[i+1,i+1]-=s;Lap[i+1,i]+=s;Lap/=vol[:,None]
def solve(M,ph=None):
    m=(M*vol).sum()/2;ph=np.full(n,-np.log(m/2)) if ph is None else ph
    for it in range(200):
        g=Lap@ph+1-M/2*np.exp(ph);d=np.linalg.solve(Lap-np.diag(M/2*np.exp(ph)),-g);a=min(1,1/abs(d).max());ph=ph+a*d
        if abs(d).max()<1e-11:break
    return ph
def cap(w,pole=0,at=0.):
    t=c if pole==0 else np.pi-c;f=np.exp(-((t-at)/w)**2);return f/(2*np.pi*(f*vol).sum())     # unit total mass
def T(M):R=np.exp(-solve(M));return R.min(),x[:-1][R.argmin()]
if __name__=='__main__':
    u=1/(8*np.pi);print('uniform mean bound: T <= m/(8 pi)')
    for w in (.8,.4,.2,.1,.05,.025): print('one cap width',w,'T*8pi/m = %.4f'%(T(cap(w))[0]/u))
    for w in (.2,.1,.05):
        print('two caps at the poles, width',w,[(m2,round(T(cap(w)+m2*cap(w,1))[0]/u,4)) for m2 in (0,.1,.5,.9,1.)])
    # (5.2): dR = L^{-1}(dM)/2 with L=1-Lap+2 dlogR.grad-|dlogR|^2, dM=-div(M b), b=beta(theta) d_theta; ring moved to the pole
    for at in (1.2,.6,.3,.15):
        M=cap(.1,0,at);R=np.exp(-solve(M));eps=1e-4;q=np.log(R);dq=np.gradient(q,c)
        fl=np.zeros(n+1);bf=-np.sin(x[1:-1]);fl[1:-1]=np.sin(x[1:-1])*bf*(M[1:]+M[:-1])/2;dM=-(fl[1:]-fl[:-1])/vol
        ph=solve(M);dph=np.linalg.solve(Lap-np.diag(M/2*np.exp(ph)),dM/2*np.exp(ph));dR=-R*dph
        Rn=np.exp(-solve(M+eps*dM));j=R.argmin();G=R[j]
        print('ring at %.2f: T*8pi=%.4f, steering derivative at min %.5f (finite difference %.5f), gain term for g=1: %.5f'%(at,R[j]/u,dR[j]/u,(Rn[j]-R[j])/eps/u,G/u))
    rng=np.random.default_rng(1);worst=9
    for q in range(100):
        A,B=[sum(rng.random()**3*cap(.1+rng.random(),0,np.pi*rng.random()) for _ in range(3)) for _ in range(2)]
        worst=min(worst,T(A+B)[0]/(T(A)[0]+T(B)[0]))
    print('superadditivity, smallest ratio of 100:',worst)
