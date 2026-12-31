"""Final check of data/loopb_-1.npz on three grids: rates in both labels, laws on C."""
from loops_c import *
p=np.load(D+'/data/loopb_-1.npz')['p']
for g in (Grid(3,16,200),Grid(4,18,400),Grid(5,20,700)):
    h=g.h0+g.basis(p,14,12); J,Jc,V,b1,a,B,th=ops(g,h); r1,r2,aC,z,t=g.laws(h); print('nx %d n %d label C %s center %s | <a_C> %.4f <zeta^2> %.4f laws on C max %.1e %.1e rms %.1e %.1e'%(g.o.nx,g.n,np.round(rates(g,J,3)[0],3),np.round(rates(g,Jc,3)[0],3),aC.mean(),(z*z).mean(),abs(r1).max(),abs(r2).max(),r1.std(),r2.std()),flush=True)
W=g.dt(h,-1)+g.o.x*(h@g.o.D.T); print('shift defect sup|V_op-(h_t+xh_x)|/sup|h_t+xh_x| %.2f'%(abs(V-W).max()/abs(W).max()))
