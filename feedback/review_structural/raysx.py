"""Same single-c statement for x(1-x) on piecewise-linear data (300 rays), 9 phases, c=0.76."""
import raycone as r; from raycone import *
r.C0=C0=np.r_[0,np.cumsum((lambda v:(v[1:]+v[:-1])/2*np.diff(X0))(X0*(1-X0)))]
B,S=bgrun(TAGS[0],128,Tend=7.8)
for T in np.arange(4.0,5.72,.2): K,a,l,Y=raysetup(B,S,T,300); print('T %.2f'%K['T'],'margin at c=0.76: %+.3f'%cone(a,l,Y,(.76,),np.geomspace(100,20000,30))[0][0],flush=True)
