from flow import *; import time
nm,n,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); t=time.time(); b=Bg(nm,n); c=Cone(b,N); X=c.X; print('%.0fs'%(time.time()-t))
X1,P1=evolve(b,X,np.c_[c.ps,b_V(b.at(0),X)]); do,dc,g,mm=c.test(X1,P1); print('return defect of psi*: outer %.4f core %.4f of the bound; growth rate of m*(1) %.4f; V: V->%.4g V'%(do[0],dc[0],np.log(abs(g[0]))/b.H,c.shift),'sign',np.sign(g[0]),'%.0fs'%(time.time()-t))
