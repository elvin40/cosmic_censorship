"""Refinement of data/loop.npz: more time harmonics, least-norm Gauss-Newton steps on the two laws on C only, alternated with descent of log|M^4|/(4H). Output data/loop2.npz (resumes)."""
from loops import *
nm0,nk=6,12; nm=14; f=D+'/data/loop2.npz'; g=Grid(3,12,96)
if os.path.exists(f): p=np.load(f)['p']
else: p=np.zeros((nm,2,nk)); p[:nm0]=np.load(D+'/data/loop.npz')['p'].reshape(nm0,2,nk); p=p.ravel()
wt=np.repeat(1/(1+np.arange(nm)/3.),2*nk)                      # weight: smaller steps in high harmonics
def LW(p): r=g.laws(g.h0+g.basis(p,nm,nk)); return np.r_[r[0],r[1]]
def jac(F,p,e=1e-6): f0=np.atleast_1d(F(p)); return f0,np.array([(np.atleast_1d(F(p+e*v))-np.atleast_1d(F(p-e*v)))/(2*e) for v in np.eye(len(p))]).T
R=lambda p:g.rates(g.h0+g.basis(p,nm,nk),pw=4)
def rst(p,it=6):
    for _ in range(it):
        f0,J=jac(LW,p); d=wt*np.linalg.lstsq(J*wt,-f0,rcond=1e-7)[0]; p=p+d*min(1,.05/np.linalg.norm(d))
        if abs(f0).max()<1e-10: break
    return p
p=rst(p); print('laws %.1e'%abs(LW(p)).max(),'bound %.3f'%R(p),'rates',np.round(g.rates(g.h0+g.basis(p,nm,nk))[0],3),flush=True); st=.01
for k in range(int(sys.argv[1])):
    f0,J=jac(LW,p); _,G=jac(R,p); JW=J*wt; gw=G[0]*wt; gw=gw-np.linalg.lstsq(JW,JW@gw,rcond=1e-7)[0]; gw/=np.linalg.norm(gw); r0=R(p)
    while st>1e-5:
        q=rst(p-st*wt*gw,2)
        if R(q)<r0 and abs(LW(q)).max()<1e-5: p=q; st*=1.5; break
        st/=2
    if k%5==0 or st<=1e-5: print(k,'laws %.1e'%abs(LW(p)).max(),'bound %.3f'%R(p),'rates',np.round(g.rates(g.h0+g.basis(p,nm,nk))[0],3),'step %.1e'%st,flush=True); np.savez(f+'.tmp.npz',p=p); os.replace(f+'.tmp.npz',f)
    if st<=1e-5: break
for G2 in (Grid(3,16,200),Grid(4,18,500)):
    h=G2.h0+G2.basis(p,nm,nk); r1,r2,a,z,t=G2.laws(h); F=G2.o.rhs(h); d=G2.dt(h,-1)-F; e=np.linalg.norm(d-d[:,:1])/np.linalg.norm(F-F[:,:1]); r=G2.rates(h,6)
    print('CHECK nx %d n %d rates %s mult %s | kappa %.5f <zeta^2> %.5f laws on C %.1e %.1e | a_C [%.3f,%.3f] theta_C [%.2f,%.2f] f_C [%.2f,%.2f] | relative residual of the field equation inside %.2f'%(G2.o.nx,G2.n,np.round(r[0],3),np.round(r[1][:3],2),a.mean(),(z*z).mean(),abs(r1).max(),abs(r2).max(),a.min(),a.max(),t.min(),t.max(),(t*t-z*z).min(),(t*t-z*z).max(),e),flush=True)
