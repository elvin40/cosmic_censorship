"""Real zeros in lam>0 and winding number of A(lam;cT)(lam-1)(lam-1/2) along the An-Zhang family."""
from evans import *
from scipy.optimize import brentq
import sys
from az_shoot import interior
def f(cT,l): return A(cT,l)*(l-1)*(l-.5)
def real_zeros(cT,lmax):
    g=np.r_[np.arange(.0525,2.2,.05),np.geomspace(2.2,lmax,45)]; v=np.array([f(cT,l).real for l in g]); z=[]
    for i in np.where(v[1:]*v[:-1]<0)[0]: z.append(brentq(lambda l:f(cT,l).real,g[i],g[i+1],xtol=1e-9))
    return z
def winding(cT,R,l0=.06,H=None,n=60):
    H=H or R; path=np.r_[l0-1j*np.geomspace(1e-3,H,n)[::-1]*0+0] if False else None
    im=np.sinh(np.linspace(0,np.arcsinh(H/.05),n))*.05
    pts=np.r_[l0+1j*im[::-1]][::-1]       # half contour, conj symmetry: from real l0 up, across, down to R
    top=np.linspace(l0,R,n)[1:]+1j*H; right=R+1j*im[::-1][1:]
    c=np.r_[pts,top,right]; a=np.array([f(cT,l) for l in c]); d=np.angle(a[1:]/a[:-1]); return -2*d.sum()/(2*np.pi),abs(d).max()
if __name__=='__main__':
    for cT in [float(s) for s in sys.argv[1].split(',')]:
        z=real_zeros(cT,max(8,2.*np.sqrt(abs(cT))+6)); w=winding(cT,max(4.,1.3*(z[-1] if z else 1)))
        print('cT %.5g y* %.6f real zeros'%(cT,interior(cT,T=55).y[0,-1]),np.round(z,6),'count by winding %.3f (max step %.2f)'%w,flush=True)
