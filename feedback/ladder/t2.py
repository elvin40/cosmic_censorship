import numpy as np; from full import S; from blk import BLK
import sys; P=int(sys.argv[1])
for nt in (24,48,96,192):
  for nx in (8,20,40):
    s=S(nt,2,nx,p=P); rng=np.random.default_rng(0); h=np.outer(np.cos(np.pi*s.sg),1-s.x)+np.outer(np.sin(np.pi*s.sg),s.x**2)*.3
    f,J=s.rhs(h,True); ht=s.Dt@h; c=ht.ravel(); r=c/np.linalg.norm(c); B=BLK(s,3.,J,c,r); b=rng.standard_normal(len(c)+1); x=B.raw(b); print(nt,nx,np.linalg.norm(b-B.mul(x))/np.linalg.norm(b))
