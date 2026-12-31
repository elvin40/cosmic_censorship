# incoming cones from round balls |x|<c at t=0 in the metric eta + (2M/r) k k; a=0 for tau<0, a=1 for tau>0.
# M = m0 e^{-3n} F(r e^{n}/R0), n=max(tau,0); prints when the first generator reaches the axis after meeting the body.
import numpy as np
from scipy.integrate import solve_ivp
m0,R0=0.05,1.0
F=lambda s:(2/np.pi)*(np.arctan(s)-s/(1+s*s)); Fp=lambda s:(4/np.pi)*s*s/(1+s*s)**2
et=np.diag([-1.,1,1])           # (t,x,z)
def wl(tau):
    if tau<0: return np.array([tau,0,0.]),np.array([1.,0,0]),np.array([0,0,1.]),0.,0.
    c,s=np.cosh(tau),np.sinh(tau); return np.array([s,0,c-1]),np.array([c,0,s]),np.array([s,0,c]),1.,tau
def tauret(x):
    t,X,z=x; tau=t-np.hypot(X,z)
    if tau<0: return tau
    # (t-s)^2=(z+1-c)^2+X^2 -> t^2-(z+1)^2-X^2-1 = 2(t s-(z+1)c)=: solve for w=e^tau
    Z=z+1; Q=t*t-Z*Z-X*X-1; A=t-Z; B=t+Z   # A w - B/w = Q ; 
    # stable form, A may be tiny; retarded root
    D=np.sqrt(max(Q*Q+4*A*B,0)); c=[]
    if Q>=0: c=[2*B/(-Q-D) if (Q+D)!=0 else np.nan,(Q+D)/(2*A) if A!=0 else np.nan]
    else: c=[(Q-D)/(2*A) if A!=0 else np.nan, 2*B/(-Q+D)]
    b=[]
    for w in c:
        if np.isfinite(w) and w>0:
            y=wl(np.log(w))[0]
            if t-y[0]>=0: b.append(np.log(w))
    return max(b)
def fields(x):
    tau=tauret(x); y,u,e,a,n=wl(tau); d=x-y; ul=et@u; r=max(-ul@d,1e-12); k=d/r; kl=et@k; rc=(et@e)@d
    dtau=-kl; dr=-ul+kl*(1+a*rc); dk=(et-np.outer(dtau,ul))/r-np.outer(dr,kl)/r
    m=m0*np.exp(-3*n); R=R0*np.exp(-n); s=r/R; M=m*F(s); Mr=m/R*Fp(s); Mt=-3*a*M+a*r*Mr
    return M/r,(Mt*dtau+Mr*dr)/r-M*dr/r**2,k,dk
def rhs(l,Y):
    x,p=Y[:3],Y[3:]; h,dh,k,dk=fields(x); pu=et@p; kp=k@p
    return np.concatenate([pu-2*h*kp*k, dh*kp**2+2*h*kp*(dk@pu)])
def start(c,al):
    x=np.array([0.,c*np.sin(al),c*np.cos(al)]); h,_,k,_=fields(x)
    n=np.array([0,np.sin(al),np.cos(al)]); V=-n      # slice t=0: unit normal N=(1/sqrt(1+2h))(...)
    gi=et@et@et-2*h*np.outer(k,k); N=-gi[:,0]/np.sqrt(-gi[0,0]); g=et+2*h*np.outer(et@k,et@k)
    T=V-0*V; T=V/np.sqrt(V@g@V); return np.concatenate([x,g@(N+T)])
def axis(c,al):
    f=lambda l,Y:Y[1]; f.terminal=True; f.direction=-1
    s=solve_ivp(rhs,[0,1.3*c],start(c,al),events=f,rtol=1e-10,atol=1e-12,method='DOP853',max_step=c/200)
    if len(s.t_events[0])==0: return None
    Y=s.y_events[0][0]; return s.t_events[0][0],Y[0]-np.hypot(Y[1],Y[2]),Y[0],Y[2]
if __name__=='__main__':
    # check: H=0 kept, and self-consistency of tauret
    for x in ([5.,.1,3.],[50,.01,48.9],[500,.001,498.99]):
        x=np.array(x); y=wl(tauret(x))[0]; assert abs((x-y)@et@(x-y))<1e-6*x[0]**2,x
    print('u* = 1 (a=1), flat value of axis crossing: affine length c, u = c')
    for c in (20,50,100,200,400):
        best=None
        for b in np.geomspace(.05,20,24):       # impact parameter in units of the body radius at the meeting time (~2 R0/c)
            al=b*(2/c)/(c/2); r=axis(c,al)
            if r and (best is None or r[0]<best[1][0]): best=(b,r)
        b,r=best; print(f'c={c}: impact {b:.2f} R, affine length from ball {r[0]:.3f} (C0 crossed near {c/2}), u at axis {r[1]:.3f}, t={r[2]:.2f}, z={r[3]:.2f}',flush=True)
