"""independent solver: global polynomial collocation of examples/dss.py (no series at C, no lines), started from the two-sided solution"""
from load import *; import dss
s,u=load('sol/second_K48.npz')
for nt,nx in ((32,72),(40,88)):
    p0=dss.Prob(s.nt,nx); v=np.r_[sample(s,u,p0.o.x)[0].ravel(),.5/u[-1]]; p=dss.Prob(nt,nx); w=dss.resample(p0,v,p); w,r,ok=p.newton(w,tol=1e-10,it=15); i=dss.info(p,w); print('old solver',nt,nx,'converged',ok,'res %.1e'%r,{k:round(float(q),7) for k,q in i.items()},flush=True)
