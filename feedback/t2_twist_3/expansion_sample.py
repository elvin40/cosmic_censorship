"""Random type III states with w<=2: is min(D+,D-) ln|rho| negative? rho = normalized expansion of the repeated null direction."""
import numpy as np, typeIII as T
from expansion import rho
rng=np.random.default_rng(5); out=[]
for t in range(1500):
    x=np.r_[rng.normal(size=4)*rng.choice([.3,1,3]),np.sqrt(2*rng.uniform(.001,1))]; x[0]+=rng.choice([0,1,2]); root=rng.choice([1,-1])
    try:
        sg=min((1,-1),key=lambda q:abs(rho(x,root,q)[0])); sh,r=rho(x,root,sg); h=1e-4; a,b=T.V(x,root),T.U(x,root)
        f=lambda y:np.log(abs(rho(y,root,sg)[1])); D=lambda u:(f(x+h*u)-f(x-h*u))/(2*h)
        if abs(sh)<1e-5*(1+abs(r)) : out.append((D(b+a),D(b-a),x[4]**2,abs(r),*x[:4],abs(T.target(x,1)[0]-T.target(x,-1)[0])))
    except Exception: pass
out=np.array(out); m=np.minimum(out[:,0],out[:,1]); print('samples',len(out),' quantiles of min(D+,D-)ln|rho|:',np.round(np.quantile(m,[0,.1,.5,.9,.99,1]),3),' fraction >=0:',np.mean(m>=0))
i=np.argsort(-m)[:12]; print(np.round(np.c_[m[i],out[i]],3))
