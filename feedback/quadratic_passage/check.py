"""Self-checks. (1) R and L of limitgap.py solve their equations and the identity d/dU int r^2 dm=-(3/4)int int_{V'<V}L(V)R(V')(r(V)-r(V'))^2 holds for a smooth y (quadrature, finite difference in U with exact dy/dU).
(2) weights of opt.py evaluated on a finer grid in t and x (argument 'fine name nt ne k eps')."""
import sys,numpy as np
from limitgap import *
if len(sys.argv)==1:
    Z=19.43; mu=zeros(Z)[0]; nu=mu+1; q,w=np.polynomial.legendre.leggauss(300); u=(1+q)/2*Z; c=w/2*Z*2*u/3; z=u*u/3
    Fs=lambda z:np.sqrt(3*z)**(-nu)*jv(nu,np.sqrt(3*z)); ls=lambda z:np.sqrt(3*z)**mu*jv(mu,np.sqrt(3*z)); F,l=Fs(z),ls(z); i=np.arange(300); up=i[:,None]<i[None]; lo=i[:,None]>i[None]
    h=1e-5; IF=np.array([.75*sum(w2/2*(Z*Z/3-a)*Fs(a+(1+q)/2*(Z*Z/3-a))) for a in z[::30] for w2 in [w]]); print('R: relative defect %.1e'%abs((nu*F+z*(Fs(z*(1+h))-Fs(z*(1-h)))/(2*h*z))[::30]/IF-1).max())
    Il=np.array([.75*sum(w/2*a*ls(a*(1+q)/2)) for a in z[::30]]); print('L: defect relative to the maximum %.1e'%(abs((mu*l-z*(ls(z*(1+h))-ls(z*(1-h)))/(2*h*z))[::30]-Il).max()/abs(Il).max()), 'l(zeta_c)/max l %.1e'%(abs(ls(Z*Z/3))/l.max()))
    # identity at U=1, V=-zeta: y=R*r, r smooth; dy/dU=(3/4)int_{V_c}^V y
    r=lambda z:np.sin(.11*z)+.3*z/20; U=1.; from scipy.integrate import quad as Qd
    yU=lambda z0:.75*sum(w/2*(Z*Z/3-z0)*(lambda s:Fs(s)*r(s))(z0+(1+q)/2*(Z*Z/3-z0))); rU=np.array([(yU(a)-r(a)*.75*sum(w/2*(Z*Z/3-a)*Fs(a+(1+q)/2*(Z*Z/3-a))))/Fs(a) for a in z]); mU=np.array([l[k]*.75*sum(w/2*(Z*Z/3-a)*Fs(a+(1+q)/2*(Z*Z/3-a)))-F[k]*.75*sum(w/2*a*ls(a*(1+q)/2)) for k,a in enumerate(z)])
    lhs=(c*(2*r(z)*rU*l*F+r(z)**2*mU)).sum(); rhs=-.75*sum(c[k]*l[k]*sum(w/2*(Z*Z/3-a)*(lambda s:Fs(s)*(r(s)-r(a))**2)(a+(1+q)/2*(Z*Z/3-a))) for k,a in enumerate(z)); print('identity: left %.8e right %.8e'%(lhs,rhs)); print('conservation: %.1e'%abs((c*(rU*l*F+r(z)*mU)).sum()/abs(lhs)))
else:
    from opt import *; nm=sys.argv[2]; v=np.load(D+'/logs/opt_%s.npy'%nm); o=Opt(nm,int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])); k=np.array([o.slice(v,i,1.,False)[0] for i in range(o.n)]); print(nm,'nodes',o.b.N,'steps',o.n,'mean top %.4f, lambda_1 %.4f: margin %+.4f'%(k.mean(),o.rates[0],o.rates[0]-k.mean()),flush=True)
