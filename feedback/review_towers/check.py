import numpy as np
# Kasner -dt^2+sum t^{2p_i}dx_i^2, t decreasing to 0. Slice t=1, ellipsoid semiaxes L_i (rescaled); after ratio th semiaxes L_i th^{a_i}, a_i=1-p_i.
# Nested tower condition: past cone of each point of the smaller ellipsoid at t=th meets t=1 inside the first ellipsoid.
def p(u):
    D=1+u+u*u; return np.array([-u,1+u,u*(1+u)])/D
x,w=np.polynomial.legendre.leggauss(40)
rng=np.random.default_rng(0)
def reach(c,pp,th):   # null geodesics with conserved momenta c: displacement in x
    t=.5*(1-th)*x+.5*(1+th); W=.5*(1-th)*w
    E=np.sqrt(((c[:,None,:]**2)*t[None,:,None]**(-2*pp)).sum(2))
    return ((c[:,None,:]*t[None,:,None]**(-2*pp))/E[:,:,None]*W[None,:,None]).sum(1)
def margin(pp,L,th,N=1500):
    a=1-pp; r=rng.normal(size=(N,3)); r/=np.linalg.norm(r,axis=1)[:,None]
    c=rng.normal(size=(N,3)); c=np.vstack([c,np.eye(3),-np.eye(3)])
    y=reach(c,pp,th)
    n=r/L*1.0; n/=np.linalg.norm(n,axis=1)[:,None]     # support functions
    n=np.vstack([n,np.eye(3)])
    big=np.sqrt((n**2*L**2).sum(1)); small=np.sqrt((n**2*(L*th**a)**2).sum(1)); cone=(n@y.T).max(1)
    return ((big-small-cone)/big).min()
for u in (1.,1.618,3.,10.):
    pp=p(u); a=1-pp; Rm=None
    for th in (.9,.99):
        print('u',u,'th',th,'L=1.2*sqrt3/(1-p3)',np.round(1.2*3**.5/a[2],2),'margin/(1-th)',round(margin(pp,np.ones(3)*1.2*3**.5/a[2],th)/(1-th),4),
              ' L=0.95/(1-p3):',round(margin(pp,np.ones(3)*.95/a[2],th)/(1-th),4))
    # curvature on slice t=1: E_ij = k_i(sum k)-k_i^2 form, |E| = |p_i(1-p_i)|
    print('   |E|=',np.linalg.norm(pp*(1-pp)),' u*|E|=',u*np.linalg.norm(pp*(1-pp)))
# stiff FLRW p=1/3: ball radius R: nested iff R>1.5, round sphere trapped iff R>3
for R in (1.45,1.6,2.,2.9): 
    pp=np.ones(3)/3; print('FLRW R',R,'nested margin/(1-th)',round(margin(pp,np.ones(3)*R,.99)/.01,4),'theta+ of |x|=R:',round(2/R-2/3,4))
