"""Hawking mass on past cones in Kasner (-1/3,2/3,2/3), g=-dt^2+t^(-2/3)dx^2+t^(4/3)(dy^2+dz^2).
(a) past cone N of the ideal point O (t->0), cut t=1; (b) past cone of the regular point q=(t=1,x=0)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
P=np.array([-1/3,2/3,2/3])
gx,gw=leggauss(400)
def D(f,par):  # d/dalpha on (0,pi) staggered grid, par=+1 even, -1 odd at both poles
    n=len(f); F=np.concatenate([f,par*f[::-1]]); k=np.fft.fftfreq(2*n,1/(2*n)); k[n]=0
    # f(alpha), alpha=(j+1/2)pi/n; reflection alpha->2pi-alpha
    return np.real(np.fft.ifft(1j*k*np.fft.fft(F)))[:n]
def fejer(n):  # exact for int_0^pi of odd (sine-series) functions on the staggered grid
    a=(np.arange(n)+.5)*np.pi/n; k=np.arange(1,n+1,2)
    return (4/n*np.sin(np.outer(a,k))/k*np.where(k==n,.5,1)).sum(1)
def hawking(al,t,x,r):
    """cut of a cone: curve (t,x,rho=r)(alpha) rotated; returns m_H, area radius, |H|^2, area element"""
    n=len(al); d=lambda f,p:D(f,p)
    T1,X1,R1=d(t,1),d(x,1),d(r,-1); T2,X2,R2=d(T1,-1),d(X1,-1),d(R1,1)
    a=t**(-2/3); b=t**(4/3)              # g_xx, g_rr
    G=lambda A,B:-A[0]*B[0]+a*A[1]*B[1]+b*A[2]*B[2]
    e=(T1,X1,R1); gaa=G(e,e); gpp=b*r*r
    # acceleration nabla_e e : Gamma^t_xx=p t^(2p-1), Gamma^x_tx=p/t
    A=(T2+(-1/3)*t**(-5/3)*X1**2+(2/3)*t**(1/3)*R1**2, X2+2*(-1/3)/t*T1*X1, R2+2*(2/3)/t*T1*R1)
    # nabla_phi phi : (Gamma^t = 2/3 t^(1/3) r^2, 0, -r)
    B=((2/3)*t**(1/3)*r**2, 0*r, -r)
    H=[A[i]/gaa+B[i]/gpp for i in range(3)]
    c=G(H,e)/gaa; H=[H[i]-c*e[i] for i in range(3)]
    H2=G(H,H); dA=np.sqrt(gaa*gpp); w=2*np.pi*fejer(n)
    area=(w*dA).sum(); R=np.sqrt(area/4/np.pi)
    return R/2*(1-(w*H2*dA).sum()/16/np.pi),R,H2,dA*w
def I(f,lo,hi):  # vectorised Gauss-Legendre, lo/hi arrays
    s=lo+(hi-lo)*(gx+1)[:,None]/2; return (gw[:,None]*f(s)).sum(0)*(hi-lo)/2
def coneO(n,t=1.):
    al=(np.arange(n)+.5)*np.pi/n; c1=np.cos(al); c=np.sin(al)**3; w=t**(1/3)
    # split at the scale w~|c|^(1/3) for accuracy near the poles: w = sin(al)*sinh(u)
    s=np.sin(al); U=np.arcsinh(w/s)
    r=I(lambda u:3*c*s*np.cosh(u)/np.sqrt(c**2+c1**2*(s*np.sinh(u))**6),0*U,U)
    x=I(lambda u:3*c1*(s*np.sinh(u))**6*s*np.cosh(u)/np.sqrt(c**2+c1**2*(s*np.sinh(u))**6),0*U,U)
    return al,np.full(n,t),x,r
if __name__=="__main__":
    for n in (64,128,256):
        al,t,x,r=coneO(n); m,R,H2,dA=hawking(al,t,x,r)
        # normals at t=1 (Euclidean slice): theta_out = H_S-(1-p(nu,nu)), theta_in=-H_S-(1-p)
        X1,R1=D(x,1),D(r,-1); nu1=R1/np.hypot(X1,R1); q=1-(P[0]*nu1**2+P[1]*(1-nu1**2))
        Hs=np.sqrt(np.maximum(H2+q*q,0)); to=Hs-q; vol=np.pi*abs((r**2*X1).sum())*np.pi/n
        print(f"N, t=1 cut n={n}: 2m/R={2*m/R:.8f} R={R:.6f} vol={vol:.6f} theta_out min {to.min():.5f} (alpha={al[to.argmin()]:.3f}) max {to.max():.5f}  pole {to[0]:.5f} equator {to[n//2]:.5f}")
    # (b) cone of q: null geodesics with unit initial momentum c at t=1; cut at affine parameter lam (dt/dlam=sqrt(sum c^2 t^-2p))
    n=48; al=(np.arange(n)+.5)*np.pi/n; c1,c=np.cos(al),np.sin(al)
    f=lambda s:np.sqrt(c1**2*s**(2/3)+c**2*s**(-4/3))
    for lam in (.05,.1,.2,.5,1):
        lo=np.ones(n); hi=lo+1e3*(1+lam)
        for _ in range(70):
            t=(lo+hi)/2; big=I(lambda s:1/f(s),1+0*t,t)>lam; hi=np.where(big,t,hi); lo=np.where(big,lo,t)
        x=c1*I(lambda s:s**(2/3)/f(s),1+0*t,t); r=c*I(lambda s:s**(-4/3)/f(s),1+0*t,t)
        m,R,H2,dA=hawking(al,t,x,r)
        print(f"cone of q, affine cut {lam}: R={R:.5f} 2m/R={2*m/R:.6e}  m/(R^5 Q0000/90)={m/R**5*90*27/8:.5f}  min|H|^2 R^2={H2.min()*R*R:.4f}")
    for T in (1.5,3,10,100,1e3,1e4,1e6):   # cuts t=T, should approach the value of N
        al=(np.arange(256)+.5)*np.pi/256; s=np.sin(al); c1=np.cos(al)
        k=T**(-1/3)     # smallest useful direction scale
        c=T*s*(s**2+k**2); f=lambda s:np.sqrt(c1**2*s**(2/3)+c**2*s**(-4/3))
        w=T**(1/3); W=lambda F:I(lambda v:F(np.exp(v)),0*al,np.log(w)+0*al)
        r=W(lambda v:3*c*v/np.sqrt(c**2+c1**2*v**6)); x=W(lambda v:3*c1*v**7/np.sqrt(c**2+c1**2*v**6))
        m,R,H2,dA=hawking(al,T+0*al,x,r)
        print(f"cone of q, cut t={T}: R/t={R/T:.5f} 2m/R={2*m/R:.6f}")
