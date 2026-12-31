"""Surfaces of revolution ds^2+r(s)^2 dphi^2. Checks, for the first Laplace eigenvalue lam (function u, w=|grad u|):
 (B) int |grad w|^2 + K w^2 <= lam^2        (Bochner + Kato)
 (M) mu(-Lap+K) <= lam
 (W) lam <= 32 l^2/A1^2 on surfaces with mu >= 0 (l = equator length, A1 = half area)
 (E) D(lam)[h] for trace-free h with h(grad u,grad u) maximal, against finite differences and the bound of Theorem 3."""
import numpy as np, scipy.linalg as sl
from scipy.integrate import cumulative_trapezoid as ct
def surf(R,z,n=1600):                       # profile curve -> arclength, cell midpoints
    x=np.linspace(0,np.pi,20001); s=ct(np.hypot(np.gradient(R(x),x),np.gradient(z(x),x)),x,initial=0)
    L=s[-1]; e=np.linspace(0,L,n+1); c=(e[1:]+e[:-1])/2; X=np.interp(c,s,x),np.interp(e,s,x)
    re=R(X[1]); re[0]=re[-1]=0; return c,e,R(X[0]),re
def eig(m,rc,re,h,q=None,V=None,ps=None,pa=None):  # angular mode m; metric a^2 ds^2 + b^2 r^2 dphi^2 with ab=1 via ps=a^2
    ps=np.ones_like(rc) if ps is None else ps; pe=np.r_[ps[0],(ps[1:]+ps[:-1])/2,ps[-1]]
    f=re/pe/h; d=(f[1:]+f[:-1])+h*(m*m*ps/rc+(0 if V is None else V*rc)); o=-f[1:-1]
    M=rc*h; S=1/np.sqrt(M); w,v=sl.eigh_tridiagonal(d/M,o*S[1:]*S[:-1],select='i',select_range=(0,1)); return w,v*S[:,None]
def run(name,R,z):
    c,e,rc,re=surf(R,z); h=e[1]-e[0]; K=-np.gradient(np.gradient(rc,h,edge_order=2),h,edge_order=2)/rc
    K[:3]=K[3]; K[-3:]=K[-4]; A=2*np.pi*(rc*h).sum()
    lam0=eig(0,rc,re,h)[0][1]; lam1=eig(1,rc,re,h)[0][0]; mu=eig(0,rc,re,h,V=K)[0][0]
    u=eig(0,rc,re,h)[1][:,1]; w=np.gradient(u,h); I=lambda f:(f*rc*h).sum()/(u*u*rc*h).sum()
    B=I(np.gradient(w,h)**2+K*w*w)
    # trace-free deformation: ds^2 stretched by 1+2 eps b, phi by 1-2 eps b (area fixed), b=bump vanishing at the poles
    b=np.sin(np.pi*c/e[-1])**2; ep=1e-4
    dl=(eig(0,rc,re,h,ps=1+2*ep*b)[0][1]-eig(0,rc,re,h,ps=1-2*ep*b)[0][1])/(2*ep); pred=-2*I(b*w*w)
    l=2*np.pi*rc.max() if name[0]=='c' else 2*np.pi*np.interp(e[-1]/2,c,rc)
    lam=min(lam0,lam1); W=32*l*l/(A/2)**2
    print(f"{name:12s} D={e[-1]:8.3f} A={A:7.3f} l={l:7.4f} lam={lam:9.5f} mu={mu:10.5f} B/lam0^2={B/lam0**2:7.4f} W/lam={W/lam:8.3f} dlam={dl:9.5f} pred={pred:9.5f}")
    assert B<=lam0**2*(1+2e-3) and mu<=lam*(1+2e-3) and abs(dl-pred)<=3e-3*abs(pred)
    if mu>=0: assert lam<=W
for k in (1,3,10,30,100): run(f"c-prolate {k}",lambda x,k=k:np.sin(x),lambda x,k=k:-k*np.cos(x))
for n in (.8,.6,.4,.2): run(f"dumbbell {n}",lambda x,n=n:np.sin(x)*(n+(1-n)*np.cos(x)**2)*1.5,lambda x:-2*np.cos(x))
print("all assertions passed")
