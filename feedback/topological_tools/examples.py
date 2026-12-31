"""Planar flow x'=x^2/(1+x^2), y'=xy-y^3: S={0} is an isolated invariant set in the boundary of two open forward invariant sets U+-={x>0,+-y>0}, and S attracts the open set {x<0}.
Solenoid F(th,w)=(2th, w/4+e(th)/2): every bounded scalar has zero mean derivative along the expanding direction on a long unstable arc."""
import numpy as np; from scipy.integrate import solve_ivp
f=lambda t,z:[z[0]**2/(1+z[0]**2),z[0]*z[1]-z[1]**3]; rng=np.random.default_rng(1)
P=np.c_[rng.uniform(-1,-.05,200),rng.uniform(-1,1,200)]; E=np.array([solve_ivp(f,(0,4000),p,rtol=1e-8,atol=1e-10,method='LSODA').y[:,-1] for p in P]); print('200 starts with x<0: largest |z(4000)| = %.2e, largest x = %.2e'%(np.hypot(*E.T).max(),E[:,0].max())); assert np.hypot(*E.T).max()<.05 and E[:,0].max()<=1e-9
for sg in (1,-1):
    e=solve_ivp(f,(0,4000),[1e-3,sg*1e-3],rtol=1e-8,atol=1e-12,method='LSODA').y; assert (sg*e[1]>0).all() and e[0,-1]>1; print('start (1e-3,%+.0e): end (%.1f,%.2f)'%(sg*1e-3,*e[:,-1]))
th=np.linspace(0,1,200001); F=lambda th,w:np.cos(2*np.pi*th)+.3*w.real     # a scalar on the solid torus, its osc on arcs of growing length
w=0*th+0j; L=th*1.
for n in range(1,9):
    w=w/4+np.exp(2j*np.pi*L)/2; L=2*L; v=F(L,w); print('step %d: arc length %4d, net change of the scalar %.2e, oscillation %.2f'%(n,2**n,v[-1]-v[0],np.ptp(v)))
