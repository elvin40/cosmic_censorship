"""Cones of the third echoing solution (../third/sol/P3a_K56.npz), h(x), x=r/r_C; read-only use of ../third/load.py. Writes echo3.npz here."""
import sys,os;here=os.path.dirname(os.path.abspath(__file__));os.chdir(here+'/../third');sys.path.insert(0,'.')
from twom import *;from load import sample
s,u=loadm('sol/P3a_K56.npz');x=np.linspace(0,1,801)**1.;o=sample(s,u,x);h,ph,G,B=o;k=np.linspace(0,h.shape[0],8,endpoint=False).astype(int);np.savez(here+'/echo3.npz',x=x,h=h[k])
# check: theta from h against ph, G against exp(int theta^2/x)
for i in k[:3]:
    from scipy.interpolate import CubicSpline as CS
    p=np.r_[h[i,0],CS(x,h[i]).antiderivative()(x)[1:]/x[1:]];th=h[i]-p;L=CS(x,np.r_[0,th[1:]**2/x[1:]]).antiderivative()(x);gb=np.r_[1,CS(x,np.exp(L)).antiderivative()(x)[1:]/x[1:]];print(i,'phi err %.1e'%abs(p-ph[i]+ph[i,0]-p[0]).max(),'mu on C %.4f'%(1-gb[-1]/np.exp(L[-1])),'B err %.1e'%abs(gb/gb[-1]-B[i]).max(),'ptp h %.3f'%np.ptp(h[i]))
