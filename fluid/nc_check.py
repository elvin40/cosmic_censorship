"""Neilsen-Choptuik 2000 published sonic-point data at Gamma = 1.8896244169921874: V = -0.18696, V' = 1.7385."""
from sweep import *
M=64; y=start(M)
for ww in np.r_[np.linspace(1/3,.88,30),.8896244169921874]: y,res,it=background(ww,M,y)
us=y[-1]; f=lambda t: interp(y[M+1:2*M+2],M,t)*np.sqrt(us*t)
h=1e-3; print('V0',f(1.),"V'",(f(np.exp(2*h))-f(np.exp(-2*h)))/(2*h),'res',res)
