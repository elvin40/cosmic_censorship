"""q'(0): order sigma^2 of d/dy log c at y=0 (derivation in LOGCONVEX.md). Minimum of
 J = 1 - (eta+1) int p phi2 / (eta int E p^2), phi2 = e v^-e int u^(e-1) nu1 p, nu1 = eta v^-eta int E u^(eta-1), E=int u p^2.
log grid v=e^t, P=v p (so E=int P^2 dt)."""
import numpy as np,sys
from scipy.optimize import minimize
def J(P,t,D,grad=True):
    eta=D-3;e=(D-2)/2;n=len(t);dt=t[1]-t[0];v=np.exp(t)
    # linear operators as lower-triangular matrices (P,E piecewise constant at midpoints of cells, exact cell integrals)
    M=lambda a:_op(a,n,dt)
    E=dt*(np.cumsum(P*P)-.5*P*P);A=M(eta);B=M(e)   # nu1=A E ; phi2*v = v e v^-e int u^(e-1) nu1 p = weighted mean of nu1 p times v; kernel in P: u^(e-2) => a=e-1 kernel times e/(e-1)
    nu=A@E;f=C(e,n,dt)@(nu*P)                       # v*phi2
    w=dt/v;num=np.sum(w*E*P*P);den=(eta+1)/eta*np.sum(w*P*f)
    if not grad:return 1-den/num
    I=np.tril(np.ones((n,n)),-1)*dt+.5*dt*np.eye(n)
    gn=2*w*E*P+2*P*(I.T@(w*P*P))
    Cm=C(e,n,dt);z=Cm.T@(w*P);gd=(eta+1)/eta*(w*f+z*nu+2*P*(I.T@(A.T@(z*P))))
    return 1-den/num,-(gd*num-den*gn)/num**2
_c={}
def _op(a,n,dt): # a v^-a int u^(a-1) E du on cells
    k=(a,n,dt)
    if k not in _c:
        i=np.arange(n);d=i[:,None]-i[None];m=np.where(d>0,np.exp(-a*dt*d)*2*np.sinh(a*dt/2),0.);m[i,i]=1-np.exp(-a*dt/2);_c[k]=m
    return _c[k]
def C(e,n,dt): # e v^(1-e) int u^(e-2) q du
    k=('C',e,n,dt)
    if k not in _c:
        b=e-1;i=np.arange(n);d=i[:,None]-i[None]
        if abs(b)<1e-12: m=np.where(d>0,dt,0.);m[i,i]=dt/2
        else: m=np.where(d>0,np.exp(-b*dt*d)*2*np.sinh(b*dt/2)/b,0.);m[i,i]=(1-np.exp(-b*dt/2))/b
        _c[k]=e*m
    return _c[k]
if __name__=='__main__':
    n=int(sys.argv[1]);T=float(sys.argv[2]);dt=T/n;t=-T+dt*(np.arange(n)+.5);rng=np.random.default_rng(0)
    p=rng.normal(size=n);g=J(p,t,5.)[1];d=rng.normal(size=n);print('grad check',g@d,(J(p+1e-6*d,t,5.,0)-J(p-1e-6*d,t,5.,0))/2e-6)
    for D in map(float,sys.argv[3].split(',')):
        out=[]
        for k in range(12):
            c=np.cumsum(rng.normal(size=n))*.2+rng.normal()
            if k<6: c=np.exp((1.+.3*k)*t)*c   # smooth start
            r=minimize(J,c/np.linalg.norm(c),args=(t,D),jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=6000));out.append((r.fun,r.x))
        out.sort(key=lambda z:z[0]);x=out[0][1];x=x/np.abs(x).max();print('D',D,'min J',[round(o[0],5) for o in out[:4]],'P=vp:',np.round(x[::max(1,n//16)],3).tolist(),flush=True)
        np.save(f'qp_{D}_{n}_{T}.npy',np.array([t,x]))
