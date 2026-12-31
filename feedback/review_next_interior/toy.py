"""Finite-dimensional tests of the logic of Theorem A. State (y,g,w,f): y strong growing 'physical', g growing 'gauge', w slow decaying (0.97), f fast decaying (0.1)."""
import numpy as np
# 1. group action with large parameters: stable set = one point, group = rotations about (1,0). Orbit through 0 is tangent to g at 0.
pts=lambda th:(1-np.cos(th),np.sin(th)); g0=.1; th=np.array([np.arcsin(g0),np.pi-np.arcsin(g0)]); y,g=pts(th); assert np.allclose(g,g0) and abs(y[0]-y[1])>1
print('1. same line g=0.1 meets the union of group translates at y =',y,' (theta =',th,'); only the first has small theta')
# 2. rate: the orbit of (0,0,w,0) tends to 0, but not like C eps 0.6^n
n=np.arange(200); print('2. sup_n 0.97^n/0.6^n over n<200 = %.1e : converges, but is not in S(eps) for rho=0.6'%(0.97**n/.6**n).max())
# 3. stable graph y=beta(f), beta(f)=f^2: a random y with a continuous law, but conditional law given f an atom, stays on the graph
r=np.random.default_rng(0); f=r.normal(size=10**5)*1e-2;
# map with invariant graph y=f^2: y'=100(y-f^2)+0.01 f^2, f'=0.1 f
y=f**2; y1=100*(y-f**2)+.01*f**2; assert np.allclose(y1,(.1*f)**2); print('3. y=f^2 has a continuous law (std %.1e), all samples are on the invariant graph'%y.std())
# 4. Gaussian noise with nonzero y-variance, also degenerate y=cf: P(y=f^2)=0 because a line in direction (c,1) meets y=f^2 near 0 once
c=.3; s=np.roots([1,-c,0]); print('4. y=%.1f f meets y=f^2 at f ='%c,s,'-> one point if |f|<0.3; radius shrinks with c')
# 5. domain of dependence of {xi<=1+a} on slice 0, at slice tau_N, log r-scale
k=.386144725; lam=2.67408; print('5. (1-kappa)/lambda_Y = %.4f : allowed a <= const*|p-p*|^that'%((1-k)/lam)); 
for h in (1e-3,1e-6,1e-12): print('   h=%.0e a=0.01 becomes xi-1 = %.2e at the exit slice'%(h,.01*h**(-(1-k)/lam)))
