"""Regularity of N at its two poles for (eps,c). In X=x/sqrt r, zeta=sigma/r^2 (+ 0 or 1/2), N is a graph zeta=psi(X).
Least squares with all monomials of even degree <=deg on annuli rho/2<|X|<rho. If psi is C^inf the residual falls like rho^(deg+2);
a term rho^4 g(phi,log rho) that is not a polynomial leaves residual/rho^4 = const for every deg."""
import numpy as np, sys
from ncone import *
def eig(ep,cc):
    M=np.diag([ep+cc,ep-cc]); I=np.eye(2); return np.linalg.eigvals(np.block([[J@M,-.5*I],[2*M@(M-ep*I),-I+M@J]]))
def data(ep,cc,sgn,n,delta,eq,rhos):
    pts=[]
    for phi in np.arange(n)*2*np.pi/n:
        s=gen(ep,cc,phi,sgn,delta,eq); ts=np.linspace(0,s.t[-1],40000); Y=s.sol(ts); r=Y[0]; ok=r>0
        X=Y[1:3,ok]/np.sqrt(r[ok]); z=Y[3,ok]/r[ok]**2; pts.append(np.vstack([X,z+(0 if abs(z[-1])<.25 else .5),0*z+z[-1]]))
    return pts
if __name__=='__main__':
    ep,cc,n=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); eq=equator(ep,cc); print('eps',ep,'c',cc,'exponents r^nu at pole sigma=-r^2/2:',np.round(eig(ep,cc),5))
    for sgn in (1,-1):
      for delta in (1e-5,1e-7):
        P=data(ep,cc,sgn,n,delta,eq,None); A=np.hstack(P); print(' q sign',sgn,'delta',delta,'end zeta',round(P[0][3,0],4),'min |X| reached',np.hypot(*A[:2]).min(),flush=True)
        for rho in (.4,.2,.1,.05,.025):
            R=np.hypot(*A[:2]); m=(R>rho/2)&(R<rho); 
            if m.sum()<500: print('   rho',rho,'few points',m.sum()); continue
            q=A[:,m]; q=q[:,::max(1,q.shape[1]//40000)]; X=q[:2]/rho; o=[]
            for deg in (4,6,8,10):
                V=np.stack([X[0]**(d-j)*X[1]**j for d in range(0,deg+1,2) for j in range(d+1)],1); co,*_=np.linalg.lstsq(V,q[2],rcond=None); o.append(np.abs(V@co-q[2]).max()/rho**4)
            print('   rho',rho,'residual/rho^4 for deg 4,6,8,10:',' '.join(f'{v:.2e}' for v in o),flush=True)
