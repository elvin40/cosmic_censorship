"""Is the slow complex pair of the half-echo map a resolved mode? Rate and location of its eigenvector against the number of nodes M. Run from delay_direction/."""
import sys,time
sys.path.insert(0,'.')
from spectrum import *
tag=sys.argv[1];B,S=bgrun(tag,128)
for M in [int(a) for a in sys.argv[2:]]:
    t=time.time();P,C,h,R,u,Tb=hmap(B,S,5.0,M);w,V=np.linalg.eig(P);o=np.argsort(-abs(w));w,V=w[o],V[:,o];r=np.log(abs(w))/HE
    i=next(j for j in range(2,9) if abs(w[j].imag)>1e-6)
    v=np.abs(V[:,i]);x=C.o.x;g=np.abs(V[:,0])
    print(M,'(%.0fs) rates'%(time.time()-t),np.round(r[:8],4),'| pair rate %.4f phase %.3f | weight of pair vector in x>0.9: %.2f (growing mode: %.2f); |v(1)|/max %.2f (growing mode %.2f)'%(r[i],np.angle(w[i]),(v[x>0.9]**2).sum()/(v**2).sum(),(g[x>0.9]**2).sum()/(g**2).sum(),v[-1]/v.max(),g[-1]/g.max()),flush=True)
