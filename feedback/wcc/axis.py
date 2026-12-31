"""T(M) for shear energies allowed in twist-free axisymmetry: M=(sin^2 th * q(cos th))^2, q random polynomial (unit total mass). T>0 although M=0 on the axis."""
import numpy as np
from angular import *
def nrm(f): return f/(2*np.pi*(f*vol).sum())
u=1/(8*np.pi);print('sin^4: T 8pi/m = %.4f'%(T(nrm(np.sin(c)**4))[0]/u))
rng=np.random.default_rng(0);a=[T(nrm((np.sin(c)**2*np.polynomial.legendre.legval(np.cos(c),rng.standard_normal(6)))**2))[0]/u for _ in range(200)]
print('200 random profiles, degree 5: min %.4f, median %.4f, max %.4f'%(min(a),np.median(a),max(a)))
