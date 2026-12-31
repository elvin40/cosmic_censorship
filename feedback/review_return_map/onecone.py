"""One-cone functionals for random smooth theta-profiles: q_h=2 int B theta^2 dx > 0; q[D]=2 int B theta (D-mean D) dx, D=(d/ds)[N(sh)/s]; signs of dB, d a, da-mass second derivatives.
Also (ab.py functions) zeta_C=-int B theta dx/x."""
import sys,os; sys.dont_write_bytecode=True; sys.argv=['ab.py','48','64']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from ab import *
from scipy.optimize import minimize
I1=lambda f:(f@A.T)[...,-1]
def B_(h): th=h-h@A.T; e=th*th*xi; J=(e@A.T)*x; E=np.exp(J-J[...,-1:]); G=E/(E@A.T)[...,-1:]; return th,G,G@A.T
def qD(h):
    dN=np.imag(F(h*(1+1j*ep)))/ep; Df=dN-F(h); th,G,B=B_(h); return 2*I1(B*th*(Df-Df@A.T)),2*I1(B*th*th),Df
h=bg(.3); th,G,B=B_(h); dz=np.imag(geo(h+1j*ep*np.cos(3*x))[1])/ep/(1+geo(h)[1]); d=np.cos(3*x); print('q formula check %.2e'%(dz-2*I1(B*th*(d-d@A.T)))); zc=-(F(h)@A.T)[-1]; print('zeta formula check %.2e'%(zc+I1(B*np.r_[.5*(Dx@h)[0],(th/np.where(x>0,x,1))[1:]])))
rng=np.random.default_rng(0); P=np.array([np.cos(j*np.pi*x) for j in range(1,9)]); r=[]
for i in range(20000):
    c=rng.normal(size=8)/np.arange(1,9)**rng.uniform(0,2); hh=c@P; hh=hh*rng.uniform(.3,6)/np.ptp(hh); a,b,_=qD(hh); r.append(a/b)
r=np.array(r); print('q[D]/q_h over 20000 random profiles: min %.3f, share negative %.4f'%(r.min(),(r<0).mean()))
f=lambda c:(lambda a,b,_:a/b)(*qD(c@P)); best=min((minimize(f,rng.normal(size=8),method='Nelder-Mead',options=dict(maxiter=3000)) for _ in range(6)),key=lambda z:z.fun); hh=best.x@P; print('minimized q[D]/q_h %.3f, amplitude %.2f, a_C %.2f'%(best.fun,np.ptp(hh),geo(hh)[1]))
wB=wa=0
for i in range(2000):
    hh=rng.normal(size=8)/np.arange(1,9)@P; hh=hh*rng.uniform(.1,3)/np.ptp(hh); th,G,B=B_(hh*(1+1j*ep)); wB=max(wB,(B.imag/ep)[1:].max()); wa=min(wa,((G/B).imag/ep)[1:].min())
print('2000 resolved profiles: largest dB %.1e, smallest da %.1e'%(wB,wa))
