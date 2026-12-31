import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
# 1. H^k growth of an exact plane wave on Kasner (u): slope in log(1/t) of the rescaled homogeneous H^k norm
def kas(u): d=1+u+u*u; return np.array([-u,1+u,u*(1+u)])/d
def slope(u,k,N=3e3,t1=1e-2):
    p=kas(u); c=np.array([0,0,N]);       # covector conormal to N on the axis of p_3
    w2=lambda t:(c**2*t**(-2*p)).sum()
    if u==1: pass
    f=lambda L,y:[y[1],-np.exp(2*L)*w2(np.exp(L))*y[0]]   # L=log t, y=(phi, t phi_t)
    s=solve_ivp(f,[0,np.log(t1)],[1,0],rtol=1e-9,atol=1e-12,method='DOP853')
    # H^k norm^2 with energy form: J * ((t w)^{2k}|phi|^2+(t w)^{2k-2}|t phi_t|^2), J=prod t^{-(1-p_i)}=t^-2
    n=lambda t,y:t**-2.*((t*t*w2(t))**k*y[0]**2+(t*t*w2(t))**(k-1)*y[1]**2)
    return .5*np.log(n(t1,s.y[:,-1])/n(1.,s.y[:,0]))/np.log(1/t1)
print('u k  measured  predicted 1-(k-1/2)(1-p3)')
for u in (1,1.5,2):
    for k in (1,2,3,3.5,4,8): print(u,k,round(slope(u,k),5),round(1-(k-.5)*(1-kas(u)[2]),5))
# 2. smooth spectrum of the rescaled twist equation at Kasner (-1,2,2)/3 : exact rates (4,2,0,..)/3 -> gravit. rate = (growth-2)/3
def spec(n,ext,m):
    # radial * e^{i m phi}: u = x^m f(z), z=x^2 on [0,ext^2], Chebyshev, no boundary condition (outflow)
    j=np.arange(n+1); y=np.cos(np.pi*j/n); c=np.r_[2,np.ones(n-1),2]*(-1)**j
    Y=np.tile(y,(n+1,1)).T; dY=Y-Y.T; Dm=np.outer(c,1/c)/(dY+np.eye(n+1)); Dm-=np.diag(Dm.sum(1))
    z=(y+1)/2*ext**2; Dz=Dm*2/ext**2; I=np.eye(n+1); Z=np.diag(z)
    xd=m*I+2*Z@Dz; Lap=4*(Z@Dz@Dz+(m+1)*Dz)
    A=np.block([[-xd,-I],[-Lap,4*I-xd]])
    ev=np.linalg.eigvals(A); return ev[np.argsort(-ev.real)]
for m in (0,1,2):
    for n,ext in ((16,1.1),(24,1.1),(24,1.3)):
        print('m',m,n,ext,'gravitational rates',np.round((spec(n,ext,m)[:6]-2)/3,4))
# 3. |E| and width of P for large u
for u in (1,3,10,100,1000):
    p=kas(u); print('u',u,'|E| t^2',np.sqrt((p**2*(1-p)**2).sum()),'sqrt2/u',2**.5/u,'width/s',1/(1-p[2]),'sigma_c',u+u*u-.5)
