"""Slow variables of the core of a stored solution: lam(tau)=B/x on the plateau piece between core and front, intrinsic clock ds=lam dt, gt(s), dgt/ds (smoothing spline).
Scattering length of the frozen core: p = X^(z_e-1)(log X - delta_R) at the edge rate, regular at X=0 (ODE), modulo nothing."""
from common import *; from corefam import fields,prof; from scipy.interpolate import UnivariateSpline
def intr(b,f):
    X=b.x/f['rc']; z=zero(b,f)/f['rc']; hi=z*.75 if z>1.2 else 1e9; i=np.where((X>1.9)&(X<max(hi,2.4)))[0]; d=abs(f['th'][i]**2-1)+abs(f['a'][i]-1); j=i[d.argmin()]; lam=f['B'][j]/b.x[j]; g=f['rcd']/f['rc']; return lam,1-(1-g)/lam,X[j],d.min()
class Slow:
    def __init__(s,hp,t1=None):
        b=hp.b; H=b.H; s.tau=hp.tau; I=np.array([intr(b,f) for f in hp.F]); g0=np.array([f['rcd']/f['rc'] for f in hp.F]); z=np.array([zero(b,f)/f['rc'] for f in hp.F])
        s.k0=next(k for k in range(len(z)) if g0[k]>0 and k>0 and z[k]==0); s.k1=max(k for k in range(len(z)) if s.tau[k]<-.15 and z[k]>3.2)   # from the exit of the zero through the center to the front at X=3.2
        r=slice(s.k0,s.k1+1); t=s.tau[r]; lam,gt=I[r,0],I[r,1]; S=np.r_[0,np.cumsum((lam[1:]+lam[:-1])/2*np.diff(t))]; sp=UnivariateSpline(S,gt,k=4,s=len(S)*2e-3**2); s.r=r; s.S=S; s.lam=lam; s.g=sp(S); s.gp=sp.derivative()(S); s.raw=gt; s.H=H; s.def_=I[r,3]
if __name__=='__main__':
    for nm in sys.argv[1:]:
        h=Hp(nm,K); s=Slow(h); print(nm,'H %.3f: plateau of the core from tau %.2f to %.2f, intrinsic length %.3f = %.3f H, smoothing error %.4f'%(s.H,s.tau[s.r][0],s.tau[s.r][-1],s.S[-1],s.S[-1]/s.H,abs(s.g-s.raw).max()))
        for i in range(0,len(s.S),6): print('   tau %.2f s/H %.3f lam %.3f gt %.4f dg/ds*H %.3f'%(s.tau[s.r][i],s.S[i]/s.H,s.lam[i],s.g[i],s.gp[i]*s.H))
