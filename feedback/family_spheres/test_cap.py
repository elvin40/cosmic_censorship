"""standard cap: sph.capA/capB against condG with explicit H2, chart 1 vs chart 2, then interval tests."""
from stdcap import *; import time
rng=np.random.default_rng(5)
for e,k in [(1.3,.6),(4,.3),(9,.8),(.2,.9)]:
    for mid in (0,1):
        q=np.sqrt(1-k*k) if mid else k; R=rng.uniform(.05,.45,8); ph=rng.uniform(0,3,8); o=fG(1,e,q,mid,[1,0],0,zof(e,k,mid,0.),R,ph); s=np.abs(o[:,4])+o[:,5]; a=np.c_[o[:,0]/s,o[:,1]/s**2]
        n0=lambda o:np.c_[o[:,0],o[:,1]/(np.abs(o[:,4])+o[:,5])]/(np.abs(o[:,4])+o[:,5])[:,None]
        n=n0
        b=n(fcap(1,e,q,mid,0,R,0,ph)); c=n(fcap(2,1/e,q,mid,0,R,0,ph)); rho=np.sqrt(R/(1-R)); d=n(fcap(2,1/e,q,mid,1,rho,np.arctan(e*rho**3),ph)); r0=1-R
        # region B has r0=1: Q/s^2 = Delta-weighted, scales like r0 -> multiply
        b[:,1]*=(1-R if not mid else 1); c[:,1]*=(1-R if not mid else 1); print(e,k,mid,np.abs(a-b).max(),np.abs(b-c).max(),np.abs(d[:,0]-b[:,0]).max(),np.abs(d[:,1]*r0-b[:,1]).max())
for ch,box,mid in [(1,(.99,1.01,.5,.52),0),(1,(.5,.51,0,.01),0),(1,(0,.02,.71,.73),0),(1,(2.9,3,0.0,.03),0),(1,(1,1.02,.3,.32),1),(2,(0,.01,.3,.32),1),(2,(0,.01,.3,.32),0),(2,(.3,.31,.0,.02),0),(2,(.3,.31,.2,.22),1)]:
    t=time.time(); print(ch,box,mid,stdcap(ch,box,mid),round(time.time()-t,3))
