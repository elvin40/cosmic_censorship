"""Slice u+v=0 of Kilgore's gauge in a Schwarzschild end (mass M): static time t_S on it and size of k.
Gauge: r=v/2 on the cone u=1; nu=-1/2 at null infinity. u=t-r*, v=V(v_EF). Floating point illustration."""
import numpy as np
M=1.; rs=lambda r:r+2*M*np.log(r/2/M-1)
R=np.logspace(2,8,7); U=0.                       # cone u_EF=0 carries lambda=1/2: v=2r there, v_EF=2 r*(r)
def rofv(v): return v/2
prev=None
for v in R*2:
    vEF=2*rs(rofv(v)); uEF=-v                    # u = u_EF up to a constant
    tS=(uEF+vEF)/2; print('r~%.0e t_S/(2M log r)=%.4f'%(v/2,tS/(2*M*np.log(v/2))), 't_S=%.2f'%tS)
# k of the graph t_S=2M log r: leading part = Hessian; |k| r^2 -> const, so int r^(1+2g)|k|^2 r^2 dr diverges
import sympy as sp
x,y,z=sp.symbols('x y z',positive=True); r=sp.sqrt(x*x+y*y+z*z); f=2*sp.log(r); X=(x,y,z)
H=sp.Matrix(3,3,lambda i,j:sp.diff(f,X[i],X[j])); print('|Hess(2 log r)|^2 r^4 =',sp.simplify(sum(h**2 for h in H)*r**4))
