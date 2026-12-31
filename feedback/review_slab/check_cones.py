"""Ingoing cones of the Dafermos-Luk interior gauge (theta_*=theta at r=r_+) continued OUTWARD through r_+ to large r on Kerr.
Generator: sin(theta)=s*cd(a I(r,s)| m=s^2), s=sin(theta_*), I=int_{r+}^r dr'/sqrt((r'^2+a^2)^2-a^2 s^2 Delta').
No caustic <=> d theta/d theta_* > 0 (and theta/theta_* > 0 at the axis)."""
import numpy as np
from scipy.special import ellipj
from numpy.polynomial.legendre import leggauss
x,w=leggauss(400)
def I(r,s,a,rp):                       # substitute r'=1/y
    y0,y1=1/r,1/rp; y=(y1-y0)/2*x+(y1+y0)/2; q=1/y
    D=q*q-2*q+a*a
    return ((y1-y0)/2*w*q*q/np.sqrt((q*q+a*a)**2-a*a*s[:,None]**2*D)).sum(1)
ts=np.linspace(1e-3,np.pi/2-1e-4,4001); worst=9
for a in (0.1,0.5,0.9,0.99,0.999):
    rp=1+np.sqrt(1-a*a); m=9
    for r in (rp*1.01,2.5,5,20,1e3,1e8):
        s=np.sin(ts); sn,cn,dn,_=ellipj(a*I(r,s,a,rp),s*s); th=np.arcsin(np.clip(s*cn/dn,0,1))
        m=min(m,np.gradient(th,ts)[1:-1].min(),(th/ts)[0])
    print(f"a={a}: min d theta/d theta_* over r in (r+,inf) = {m:.4f};  axis value r+/sqrt(r+^2+a^2) = {rp/np.hypot(rp,a):.4f}")
    worst=min(worst,m)
assert worst>0.5; print("no caustic: OK")
