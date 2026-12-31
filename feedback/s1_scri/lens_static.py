# linear deflection of a ray by the static body: D(b) = -d/db int (M/r)(1+z/r)^2 dz ; focus of the incoming cone after the meeting
import numpy as np
from scipy.integrate import quad
F=lambda s:(2/np.pi)*(np.arctan(s)-s/(1+s*s)); Fp=lambda s:(4/np.pi)*s*s/(1+s*s)**2
def D(b):
    def f(z):
        r=np.hypot(b,z); q=1-z/r
        return -((Fp(r)/r-F(r)/r**2)*b/r*q*q+F(r)/r*2*q*(z*b/r**3))
    return sum(quad(f,*I,limit=400)[0] for I in [(-np.inf,-20),(-20,0),(0,20),(20,np.inf)])
print('point-mass check b=200: D*b =',D(200.)*200)   # 4
for m in (.05,):
  # rest-frame deflection m0 D/R0 (scaled), lab angle = 2 gamma * angle, gamma R -> R0/2, transverse b=s R
  # affine length to focus = b/(2 gamma m D/R); mR0^-1... m gamma/R -> (m0/2) e^{-n} e^{n}/R0 = m0/(2 R0) * ... with b=sR0 e^-n
  for s in (.4,.6,.8,1,1.3,1.7,2.5):
    # lab angle = 2*gamma*(m/R)*D = 2*(e^n/2)*(m0 e^{-2n}/R0)*D = m0/R0*D*e^{-n}; focus = s R0^2/(m0 D)
    print(f's={s}: D={D(s):.3f} focal length {s/(m*D(s)):.1f}, u at axis ~ {1+2*s/(m*D(s)):.1f}')
