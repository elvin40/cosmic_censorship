"""(1) floq.fl on the known threshold solution; (2) direct growth of a change of a in the evolution near the end point"""
from floq import *; import dss
from dss import Prob
z=np.load(X.E+'/sol/threshold.npz'); p=Prob(64,96)
for XL,nx in ((1.,32),(1.,44)):
    q=X.PE(48,nx,XL); H=dss.resample(p,z['u'],Prob(48,96))[:-1].reshape(48,96); u=np.r_[(H@p.o.ev(np.minimum(q.o.x,1)).T).ravel(),z['u'][-1]]; w,l=fl(q,u,160); print('threshold',nx,X.fm(X.info(q,u)),np.round(w[:6],3),np.round(l[:6],4))
