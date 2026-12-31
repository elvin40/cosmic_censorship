"""sup over h of [kappa_s + E]/(E*sup_v K2(h;[0,v])) at small amplitude (degree-4 form over products). h piecewise linear on [0,1]."""
import numpy as np,sys
from scipy.optimize import minimize
n=301;t=np.linspace(0,1,n);x=(t**2*(3-2*t))          # clustered at both ends
x=x*.999+.001*t
def cum(f): return np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(x))])
def parts(h):
    H=cum(h);H2=cum(h*h);ph=np.r_[h[0],H[1:]/x[1:]];th=h-ph;P=cum(th**2);k=np.r_[0,P[1:]/x[1:]**2];E=P[-1]
    Kc=cum(k);Kh2=cum(k*th**2);kp=cum(k*ph);kp2=cum(k*ph**2)
    rho=1-x[:-1];m=(H[-1]-H[:-1])/rho;P0=np.maximum(H2[-1]-H2[:-1]-m*m*rho,0)
    IK=Kc[-1]-Kc[:-1]
    f=((2*IK/rho-k[:-1])*P0+(Kh2[-1]-Kh2[:-1])-((kp2[-1]-kp2[:-1])-2*m*(kp[-1]-kp[:-1])+m*m*IK))/rho**2
    R=np.sum((f[1:]+f[:-1])/2*np.diff(x[:-1]))
    ks=[]
    for j in range(6,n,6):
        r=x[j]-x[:j];mm=(H[j]-H[:j])/r;p=np.maximum(H2[j]-H2[:j]-mm*mm*r,0)/r**2;ks.append(np.sum((p[1:]+p[:-1])/2*np.diff(x[:j])))
    r=rho;p=P0/r**2;ks.append(np.sum((p[1:]+p[:-1])/2*np.diff(x[:-1])))
    eps=max(P[1:]/x[1:])
    return R,E,max(ks),ks[-1],eps
if __name__=='__main__':
    R,E,ks,k1,eps=parts(x);print('linear',R/E/ks,E,k1,eps,R/E/eps)
    rng=np.random.default_rng(0);m=14
    kn=np.linspace(0,1,m)
    def mk(c): return np.interp(t,kn,c)
    for name,obj in (('R/(E k*)',lambda q:q[0]/q[1]/q[2]),('eps/k*',lambda q:q[4]/q[2]),('R/(E(eps+k1))',lambda q:q[0]/q[1]/(q[4]+q[3]))):
        b=[]
        for tr in range(6):
            c=np.cumsum(rng.normal(size=m)) if tr%2 else rng.normal(size=m)
            f=lambda c:-obj(parts(mk(c)))
            for _ in range(3): r=minimize(f,c,method='Powell',options=dict(maxiter=6,xtol=1e-3));c=r.x/np.ptp(r.x)
            b.append(-r.fun)
        print(name,np.round(b,3),np.round(c-c[0],2),flush=True)
