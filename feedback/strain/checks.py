"""(1) Kasner (-1,2,2)/3, cut t=1 of N: identity (I), transport law of zeta, slice identity, sectional threshold.
(2) twist family Y=eps*cos(th) d_phi: sign of theta_L, mean, mass, bulk integral J."""
import sys; sys.path.insert(0,'../center')
import numpy as np
from kasner_mass import coneO,hawking,D,P
from scipy.optimize import brentq,minimize_scalar
pi=np.pi
for n in (128,256):
    al,t,x,r=coneO(n); m,R,H2,dA=hawking(al,t,x,r); X1,R1=D(x,1),D(r,-1); v=np.hypot(X1,R1)
    nx,nr=R1/v,-X1/v; ex,er=X1/v,R1/v                       # normal, unit tangent (d alpha)
    pnn=P[0]*nx**2+P[1]*nr**2; Hs=np.sqrt(np.maximum(H2+(1-pnn)**2,0)); th=Hs-(1-pnn)
    ze=P[0]*nx*ex+P[1]*nr*er; I=lambda f:(f*dA).sum(); S=I(1+0*x)
    bx,br=4/3*x,r/3; Y=bx*ex+br*er; b=bx*nx+br*nr           # beta=b nu+Y
    print(f'n={n} b-1 max {abs(b-1).max():.1e}; |S|={S:.6f}; (I) lhs {I((1+pnn)*th):.6f} rhs {8*pi-2*I(ze**2):.6f}; mean zeta^2*|S|/(4pi)={I(ze**2)/4/pi:.4f}')
    V=S/2; print(f'   slice identity: int theta={I(th):.6f}  2|S|-2*int(2H)-2int k(Y,nu)={2*S-4*V-2*I(ze*Y):.6f}; int trS k={I(1-pnn):.5f}')
    d=lambda f,p:D(f,p)/v
    divY=d(Y,-1)+Y*er/r; tb=-2+divY
    chi1=-1+d(Y,-1); chi2=-1+Y*er/r; hat=(chi1-chi2)/2       # chib=-g+sym grad Y ; tracefree part diag(hat,-hat)
    kap=-(1+pnn); ray=Y*d(tb,1)-(kap*tb-tb**2/2-2*hat**2)
    divh=d(hat,1)+2*hat*er/r
    dam=Y*d(ze,-1)+ze*d(Y,-1)+tb*ze-(d(kap,1)-divh+d(tb,1)/2)
    cross=Y*d(th,1)+divY*th+kap*th
    print('   Raychaudhuri residual max',f'{abs(ray).max():.1e}',' torsion transport residual max',f'{abs(dam).max():.1e}')
    # Lie derivative of zeta (1-form, unit tangent comp): Y z' + z Y'
u,wt=np.polynomial.legendre.leggauss(400); s2=1-u*u; c=u
def fam(e):
    x=e*e*s2**2/4; N=1-e*e*(5*s2*c*c-s2**2)-e**4*s2**3*c*c; z2=e*e*s2*c*c+e**4*s2**3*c*c
    th=2*N/(1+x); av=lambda f:(wt*f).sum()/2
    return th,av(th),av(z2),av(x),1-av(th)/2+av(x)            # last: J/|S|
mn=lambda e:-minimize_scalar(lambda y:-(e*e*(5*y*(1-y)-y*y)+e**4*y**3*(1-y)),bounds=(0,1),method='bounded').fun
e1=brentq(lambda e:mn(e)-1,.1,2); e2=brentq(lambda e:fam(e)[2]-1,.1,5)
print(f'twist family: theta_L>0 everywhere for eps<{e1:.6f}; weighted mean of theta_L changes sign at eps={e2:.6f}')
print('eps  min theta  mean theta  mean zeta^2  mean x  J/|S|  1-2m/R  max|sigma_P|^2/2')
for e in (.1,.3,.6,.9,1,1.5,2,3,5,10):
    f=fam(e); x=e*e*s2**2/4; print(e,*(f'{q:.5f}' for q in (f[0].min(),f[1],f[2],f[3],f[4],f[1]/2,(x/(1+x)**2).max())))
