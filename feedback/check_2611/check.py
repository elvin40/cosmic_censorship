# 1) absorption constants of the curvature estimate (Section 4.3 of the preprint)
import numpy as np
b=lambda a1,a2,c1,c2:(c1*(3-4*a1),c2*(4*a2-3))
al,be0=b(.5,2,1,2); _,be1=b(.5,2,1,1)
b1,rh=b(1,1.5,1,1); r1,bb=b(1.5,1,1,1); a4,as_=b(0,2.5,1,2)
print("coeff a4,as,alpha,beta(i=0),beta(i=1),rho,bb:",a4,as_,10*al,10*be0+2*b1,10*be1+2*b1,2*rh+r1,bb)
M=np.array([[9,-20],[-20,45]]);print("40xy<=9x^2+45y^2 psd:",np.linalg.eigvalsh(M)>=0)
# 2) boosted Schwarzschild (linear field, mass M) seen on a maximal hyperplane t'=s of a frame with Lorentz factor G
# electric tidal tensor in frame U: E'_ij = Riem(U,i,U,j); Weyl of a static mass: E=M/r^3(I-3nn), B=0
# boost along z: transverse block E'_xx=G^2(E_xx-b^2 E_yy)... (B=0): E'_perp=G^2(E_ab+b^2 eps E eps), E'_az=G E_az, E'_zz=E_zz
def Ep(x,z,G,M=1.):            # lab position (x,0,z) relative to mass
    r=np.hypot(x,z);n=(x/r,z/r);f=M/r**3
    Exx=f*(1-3*n[0]**2);Eyy=f;Exz=-3*f*n[0]*n[1];Ezz=f*(1-3*n[1]**2)
    b2=1-1/G**2
    # dual rotation: (eps E eps)_xx=-Eyy, _yy=-Exx
    exx=G**2*(Exx-b2*Eyy);  eyy=G**2*(Eyy-b2*Exx)
    # trace check: exx+eyy+ezz = (Exx+Eyy)+Ezz = 0
    assert np.allclose(exx+eyy+Ezz,0,atol=1e-6*np.max(np.abs(exx)))
    b=np.sqrt(b2); mag=G*np.sqrt(b2)*np.abs(Exz) # |B| part of size G^2 b (Exx-Eyy)
    Bxy=G**2*b*(Exx-Eyy)
    return np.sqrt(exx**2+eyy**2+Ezz**2+2*(G*Exz)**2+2*(Bxy/1)**2)
d=1.
for v in (1e4,1e6,1e8):
    for name,G in (("G=1",1.0001),("v^1/4",v**.25),("v^1/3",v**(1/3)),("(v/d)^1/2",(v/d)**.5)):
        # half-space: lab z' >= v/G in boosted length => lab z=G*z'>=v ; lateral x
        x=v*np.logspace(-3,3,4001); best=0;bd=0
        for zz in np.logspace(0,2,81):
            z=v*zz; rho=np.hypot(x,z/G)      # distance on the slice
            E=Ep(x,z,G); best=max(best,np.max(rho**2*E))
            h=1e-4*z; dE=np.abs(Ep(x,z+h,G)-Ep(x,z-h,G))/(2*h)*G
            bd=max(bd,np.max(rho**3*dE))
        print(f"v={v:.0e} {name:10s} G={G:9.2f} sup rho^2|Riem|/M={best:.3e} (G^2/v={G*G/v:.1e})  sup rho^3|dRiem|/M={bd:.3e} (G^3/v={G**3/v:.1e})")
