"""Polish of data/loop2.npz: least-norm steps on the two laws on C with 28 time harmonics, residual on a grid of 240 midpoints; then checks on finer grids. Output data/loop3.npz"""
from loops import *
import loops_lead
nk=12; m0,nm=14,28; g=Grid(3,14,240); p=np.zeros((nm,2,nk)); p[:m0]=np.load(D+'/data/loop2.npz')['p'].reshape(m0,2,nk); p=p.ravel(); w=np.repeat(1/(1+np.arange(nm)/4.),2*nk)
LW=lambda p:np.r_[g.laws(g.h0+g.basis(p,nm,nk))[:2]].ravel()
for it in range(10):
    f0=LW(p); print(it,'laws max %.1e'%abs(f0).max(),flush=True)
    if abs(f0).max()<1e-7 or it==9: break
    J=np.array([(LW(p+1e-6*v)-LW(p-1e-6*v))/2e-6 for v in np.eye(len(p))]).T; p=p+w*np.linalg.lstsq(J*w,-f0,rcond=1e-5)[0]
np.savez(D+'/data/loop3.npz',p=p)
for G in (Grid(3,16,300),Grid(4,18,700)):
    h=G.h0+G.basis(p,nm,nk); r1,r2,a,z,t=G.laws(h); F=G.o.rhs(h); d=G.dt(h,-1)-F; e=np.linalg.norm(d-d[:,:1])/np.linalg.norm(F-F[:,:1])
    print('CHECK nx %d n %d rates %s | kappa %.5f <zeta^2> %.5f laws on C %.1e %.1e | f_C [%.2f,%.2f] | relative residual of the field equation inside %.2f'%(G.o.nx,G.n,np.round(G.rates(h,5)[0],3),a.mean(),(z*z).mean(),abs(r1).max(),abs(r2).max(),(t*t-z*z).min(),(t*t-z*z).max(),e),flush=True)
loops_lead.lead(G,h,'loop3')
