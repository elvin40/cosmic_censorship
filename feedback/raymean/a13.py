"""a on the last ray at late cones, amplitude 1-1e-6 of threshold: approach to 1/3 (homogeneous collapse)."""
from zero import *
import re
src=open('layer.py').read();exec(src[src.index("@nb.njit"):src.index("for nm,f in")].replace("@nb.njit(**O)","@nb.njit(error_model=\"numpy\")"))
for nm in ('v','v^6','cos4','pulse .7','two','log center'):
    v=geo(50,1e-8);g=FAM[nm](v);g=g-g[0];g/=np.ptp(g);s=thr(v,g,48);Q=ray(v,(1-1e-6)*s*g);r=Q[0];print(nm,'a at r/V=',{('%.0e'%x):round(float(Q[2][np.argmin(abs(r-x))]),4) for x in (.3,.1,.03,.01,3e-3,1e-3,3e-4)},flush=True)
