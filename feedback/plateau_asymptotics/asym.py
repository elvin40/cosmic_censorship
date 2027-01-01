"""(1) bound state of the frozen core above the edge for small g; (2) long-period law mu = (1+c L)H - a L (c/2)^(1/3) H^(1/3) + D with c=Z/H=2.08 from the background: residual D for a = 2.338 (Dirichlet), 1.0188 (Neumann), and a_Robin of the background. Rates: computed values."""
import numpy as np; from scatter import threshold; from scipy.optimize import brentq
from corefam import prof
L=np.log(2+3**.5); c=2.08
def grow(g,lam):
    """amplitude of the larger exponent z+ of lam=1+g(z-1)+3/(1+z) in the regular solution, lam>lam_e"""
    A,d,sol,z=threshold(g,lam,y1=40.); q=np.roots([g,lam*-1+1,lam*-1+1-g+3]); zp,zm=max(q.real),min(q.real); y=np.array([20.,21.]); p=sol(y)[0]; f=p*np.exp((z-1)*y); M=np.exp(np.outer(y,[zp-1,zm-1])-((zp-1)*20)); return np.linalg.solve(M,f*np.exp(-(zp-1)*20))[0]
for g in (.16,.155,.15,.145,.14,.13,.12,.1,.08):
    le=1-2*g+2*np.sqrt(3*g); x=le+np.geomspace(3e-5,.5,60); f=np.array([grow(g,l) for l in x]); i=np.where(f[1:]*f[:-1]<0)[0]; r=[brentq(lambda l:grow(g,l),x[j],x[j+1]) for j in i]; print('g %.3f k %.2f edge %.4f 1/delta %+.4f eigenvalues above the edge:'%(g,(1+g)/(1-g),le,1/threshold(g)[1]),np.round(r,4),flush=True)
for n,H,l in (('3',5.6625,3.0925),('4',7.5058,3.2127),('5C',9.3441,3.2879),('6',11.196,3.3378),('7 (approx.)',13.04,3.3711)):
    print('solution %-12s D: Dirichlet %.3f Neumann %.3f a=1.15 %.3f'%((n,)+tuple(l*H-(1+c*L)*H+a*L*(c/2)**(1/3)*H**(1/3) for a in (2.338107,1.018793,1.15))))
print('limit H->infinity 1+cL = %.4f'%(1+c*L))
