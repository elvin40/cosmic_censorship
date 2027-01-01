"""Plateau, limit operator y_U=(3/4)int_{V_c}^V y dV', core curve U|V|=Z^2/3. Exact solutions: R=U^nu F, F=zeta^(-nu/2)J_nu(sqrt(3 zeta)); L=U^(-mu) l, l=zeta^(mu/2)J_mu(sqrt(3 zeta)), mu=nu-1, J_mu(Z)=0 (zeta=-UV).
In the weight L/R with axis R the variance decays: rate (per unit log U) >= g = (1/2) min D/Var, D=(3/4) int int_{z'>z} l(z)F(z')(r(z)-r(z'))^2. Half period = log(2+sqrt 3) in log U. Compared with mu_1-mu_2."""
import numpy as np; from scipy.special import jv; from scipy.optimize import brentq; from scipy.linalg import eigh
LL=np.log(2+np.sqrt(3))
def zeros(Z):
    m=np.linspace(0.05,Z,4000); f=jv(m,Z); k=np.where(f[1:]*f[:-1]<0)[0]; return np.sort([brentq(lambda q:jv(q,Z),m[i],m[i+1]) for i in k])[::-1]
def gap(Z,mu,n):
    q,w=np.polynomial.legendre.leggauss(n); u=(1+q)/2*Z; w=w/2*Z; z=u*u/3; dz=w*2*u/3; big=lambda m:jve_log(m,u); lF=-(mu+1)*np.log(u)+big(mu+1); ll=mu*np.log(u)+big(mu)
    i=np.arange(n); T=np.where(i[:,None]<i[None],np.exp(np.clip(.5*(ll[:,None]-ll[None]+lF[None]-lF[:,None])+.5*np.log(dz[:,None]*dz[None]),-700,700)),0)*.75    # symmetrized jump rates
    e=np.exp(np.clip(lF[None]-lF[:,None],-700,700))*dz[None]*(i[:,None]<i[None]); h=np.exp(np.clip(ll[None]-ll[:,None],-700,700))*dz[None]*(i[:,None]>i[None]); d=.75*(e.sum(1)+h.sum(1)); ev=eigh(np.diag(d)-T-T.T,eigvals_only=True,subset_by_index=[0,2]); return ev[1]/2,ev[0]
def jve_log(m,u):
    """log J_m(u) for u<Z (positive there); power series term where it underflows"""
    from scipy.special import gammaln; j=jv(m,u); l0=m*np.log(u/2)-gammaln(m+1)+np.log1p(-np.minimum(u*u/4/(m+1),.5)); return np.where(j>1e-250,np.log(np.maximum(j,1e-300)),l0)
if __name__=='__main__':
    for H in (5.66,7.51,9.34,11.2,13.,20.,40.,80.,160.):
        Z=2.08*H; m=zeros(Z); g=[gap(Z,m[0],n)[0] for n in (300,600)]; print('H %6.2f Z %6.2f rates %.3f %.3f | contraction of the angle over one half period: %.3f (n 300), %.3f (n 600); upper bound (lambda_1-lambda_2)H = %.3f | contraction/H^(1/3) %.3f, bound/H^(1/3) %.3f'%(H,Z,1+m[0]*LL/H,1+m[1]*LL/H,g[0]*LL,g[1]*LL,(m[0]-m[1])*LL,g[1]*LL/H**(1/3),(m[0]-m[1])*LL/H**(1/3)))
