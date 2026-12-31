"""Comparison functions without the mode: psi0 with N=X^2/(1+X^2), X=x/rho_c(t0); psi_j=(sg S_H)^j psi0. Smallest label difference dc: distance of psi_{j+1} and psi_j in the units of the cone (|d rho| for x>=x_i; |d(tau/m_i)| x_i/x for x<x_i), minimized over the label of psi_{j+1}; the label of psi_j is that of the mode.
If this distance plus the width of the image is below w0, the trajectory of psi_j over one half period serves as comparison function. usage: name g"""
from ratio2 import *; from scipy.optimize import minimize_scalar
nm,g=sys.argv[1],float(sys.argv[2]); o=R(nm,g,nx=300); c=o.c; s=c.s; k=o.K[0]; c.setN(k); X=s.x/c.rc[k]; psi=np.linalg.pinv(np.vstack([c.Nop,s.mean]),rcond=1e-10)[:,:s.nx]@(X**2/(1+X**2)); Q=c.map(k); v=c.shift(k); xs=np.geomspace(.02*o.xi[0],1,500); ev=s.o.ev(xs); Rk=ev@c.Rm(k); T=ev@s.Th; i=np.searchsorted(xs,o.xi[0]); out=xs>=xs[i]
def rat(f): m=Rk@f; t=T@f; r=np.where(out,t/m,t/m[i]*xs[i]/xs); return r if (m[out]*m[-1]>0).all() else np.full(len(r),np.nan)
q=lambda f:(Rk@f)[-1]
U=path(nm)[2][0]; f0=U*o.s0/ (o.s0*q(U)) ; vv=v; cm=o.cc[0]/(q(U)*o.s0); mode=f0-cm*vv; L=[psi/q(psi)]
for j in range(4): L.append(Q@L[-1]); L[-1]=L[-1]/q(L[-1])
def dist(a,b):                                  # min over label of a, b fixed with its label
    rb=rat(b); cs=np.concatenate([np.linspace(-6,6,2401)*max(abs(cm),.05)]); d=[np.nanmax(abs(rat(a-e*vv)-rb)) if np.isfinite(rat(a-e*vv)).all() else 9e9 for e in cs]; e=cs[int(np.argmin(d))]; r=minimize_scalar(lambda e:np.nan_to_num(abs(rat(a-e*vv)-rb).max(),nan=9e9),bounds=(e-.01*max(abs(cm),.05),e+.01*max(abs(cm),.05)),method='bounded'); return r.fun,r.x
print(nm,'x_i %.1f rho_c'%g,'| distance to the mode:',' '.join('psi_%d %.4f'%(j,dist(L[j],mode)[0]) for j in range(5)),end=' | '); out_=[]
for j in range(1,4): d,e=dist(L[j],mode); out_.append('psi_%d,psi_%d %.4f'%(j+1,j,dist(L[j+1],L[j]-e*vv)[0]))
print('successive:',' '.join(out_),flush=True)
