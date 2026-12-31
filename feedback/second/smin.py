"""converged solutions: smallest singular values of the Jacobian with the phase condition"""
from load import *
for f in ('sol/second_K16.npz','sol/second_K32.npz','sol/second_K48.npz','sol/thr_two.npz'):
    s,u=load(f); r,J=s.jac(u); sv=np.linalg.svd(np.vstack([J,s.phase(u)]),compute_uv=False); d=np.linalg.lstsq(np.vstack([J,s.phase(u)]),-np.r_[r,0],rcond=1e-14)[0]; print(f,'three smallest singular values',sv[-3:],'residual %.1e next Newton step %.1e change of P %.1e'%(np.linalg.norm(r),np.linalg.norm(d),2*d[-1]),flush=True)
