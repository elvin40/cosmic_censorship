"""Repair of input (6.3): cone pulse w=(d_v-d_u)^2 w2 with shear profile h2=lam^-3 chi sin(lam s).
Model with all the features used: psi_uv=-V(u+v)psi with exponentially decaying V (interior potential, stationary).
Check: response d_v psi at late u is >= c uniformly, second primitive O(1/lam)."""
import numpy as np
V=lambda s: 3*np.exp(-s)/(1+np.exp(-s))**2
def solve(lam,U=30,h=None):
    h=h or min(.02,.15/lam); n=int(2/h); v=-1+h*np.arange(n+1); ss=np.clip(1-v**2,1e-9,None)
    c=np.where(abs(v)<1,np.exp(1-1/ss),0); p0=c*np.sin(lam*v)/lam**3   # w2 on the cone
    P=[p0]; u=0.; keep=[]
    p=p0.copy()
    for k in range(int(U/h)):
        vm=(v[1:]+v[:-1])/2; K=h*h/4*V(u+h/2+vm); q=np.zeros_like(p)
        for j in range(n): q[j+1]=q[j]+p[j+1]-p[j]-K[j]*(p[j+1]+q[j])
        p=q; u+=h; keep.append(p); keep=keep[-3:]
    a,b,c3=keep                                 # psi at u-2h,u-h,u; T=d_v-d_u
    d=lambda f:np.gradient(f,h)
    dv=d(b); wv=d(d(dv))-2*d(d((c3-a)/(2*h)))+d((c3-2*b+a)/h**2)   # d_v (T^2 w2)
    w0=d(d(d(p0)))
    return np.abs(b).max()*lam,np.linalg.norm(wv)*h**.5,np.linalg.norm(w0)*h**.5,np.linalg.norm(wv+w0*0-w0)*h**.5
for lam in (4,8,16):
    r=solve(lam); print("lam",lam,"lam*sup|w2|=%.3f  ||d_v w|| late=%.3f  cone=%.3f  difference=%.3f"%r)
