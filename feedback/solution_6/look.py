"""Location of the residual between time nodes and on a finer x grid, per time element. usage: look.py states"""
from solver import *
for f in sys.argv[1:]:
    s,h,H=load(D0+'/st/'+f if os.path.exists(D0+'/st/'+f+'.npz') else D0+'/../cone_long_period/st/'+f); u=np.array([.35,.8]); V=np.arange(s.q+1); dl=np.linalg.inv(s.cc[:,None]**V); L=(u[:,None]**V)@dl; Ld=(V*u[:,None]**np.maximum(V-1,0))@dl
    r=np.array([abs(Ld@h[i]/(H*s.ds[i])-s.o.rhs(L@h[i])).max(0) for i in range(s.N)]); print(f,'P',2*H,'nx',s.nx,'N',s.N,'q',s.q,'eps',s.eps,'ds: min %.1e max %.1e'%(s.ds.min(),s.ds.max())); print(' per time element (groups of 5):',' '.join('%.0e'%v for v in np.maximum.reduceat(r.max(1),np.arange(0,s.N,5)))); print(' per x element:',' '.join('%.0e'%r[:,e*(s.k-1):e*(s.k-1)+s.k].max() for e in range(s.ne)))
