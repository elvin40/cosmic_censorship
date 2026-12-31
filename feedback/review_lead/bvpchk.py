"""checks of the saved boundary value profile that its solver did not use: finite-difference residual, size of a (1-x)^e term at C, modes by dss.floquet, distance to the self-similar profiles"""
import os,sys; sys.dont_write_bytecode=True; os.environ['OMP_NUM_THREADS']='6'; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'ex')
import numpy as np, dss; from scipy.interpolate import CubicSpline
z=np.load('sec48.npz'); x,h,H=z['x'],z['h'],float(z['H']); n=len(h)
for nx in (90,120):
    p=dss.Prob(n,nx); u=np.r_[CubicSpline(x,h,axis=1)(p.o.x).ravel(),.5/H]; R=p.F(u).reshape(n,nx); print('nx',nx,'dss residual rms %.1e, rms for x>.05 %.1e'%(np.sqrt(np.mean(R**2)),np.sqrt(np.mean(R[:,p.o.x>.05]**2))),dss.info(p,u)); w,l=dss.floquet(p,u); print('  mult',np.round(w[:7],3),'rates',np.round(l[:7],4),flush=True)
a=z['G'][:,-1]/z['B'][:,-1]-1; am=a.mean(); e=am/(1-am); m=x>.75; y=2*(1-x[m])/.25-1
for deg in (8,12,16):
    V=np.polynomial.chebyshev.chebvander(y,deg); V=np.c_[V,(1-x[m])**e,(1-x[m])**(1+e)]; s=np.linalg.lstsq(V,h[:,m].T,rcond=1e-14); print('e=%.4f degree %d: max |coefficient of (1-x)^e| %.2e, of (1-x)^(1+e) %.1e, fit rms %.1e'%(e,deg,abs(s[0][-2]).max(),abs(s[0][-1]).max(),np.sqrt(np.mean((V@s[0]-h[:,m].T)**2))))
print('for scale: max |h_xx| at C %.2f'%abs(np.array([np.polynomial.polynomial.polyfit(1-x[m],q,8)[2]*2 for q in h[:,m]])).max())
