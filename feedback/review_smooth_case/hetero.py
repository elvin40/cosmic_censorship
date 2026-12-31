"""Is there an algebraic orbit from S-(H=1) to S+(H=-1) at k^2=1/3?  Fit, then check exactly; then sign of the flow across the curve for k^2 != 1/3."""
from ext import f; import numpy as np
from scipy.integrate import solve_ivp
def un(k,sgn=1,L=60):
    s=1/(2*(1+k)); d=1e-6; J=np.array([[(f(0,np.array([s,s])+e,k)[i]-f(0,np.array([s,s])-e,k)[i])/(2*d) for e in np.eye(2)*d] for i in (0,1)]); w,V=np.linalg.eig(J); v=V[:,np.argmax(w)].real; v=v*np.sign(-v[1])*sgn
    ev=lambda l,y,k:y[0]; ev.terminal=True
    return solve_ivp(f,[0,L],[s+1e-7*v[0],s+1e-7*v[1]],args=(k,),events=ev,rtol=1e-12,atol=1e-14,method='DOP853',max_step=.05)
for k2 in (.3,.33,1/3,.34):
    k=k2**.5;s=un(k); Sp=np.array([1/(2*(1-k)),-1/(2*(1-k))]); print(k2,'unstable orbit of S-: end',s.y[:,-1],'closest to S+',np.hypot(*(s.y-Sp[:,None])).min(), 'max rho',s.y[0].max(),flush=True)
k=3**-.5; s=un(k); Sp=np.array([1/(2*(1-k)),-1/(2*(1-k))]); j=np.argmin(np.hypot(*(s.y-Sp[:,None]))); Y=s.y[:,:j]
for deg in (1,2,3):
    idx=[(i,m) for i in range(deg+1) for m in range(deg+1-i)]; M=np.array([[a**i*b**m for i,m in idx] for a,b in Y.T]); u,sv,v=np.linalg.svd(M,full_matrices=False); print(deg,sv[-2:]/sv[0],dict(zip(idx,np.round(v[-1]/np.abs(v[-1]).max(),7))))
