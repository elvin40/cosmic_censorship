"""known solution: start with relative errors s in all unknown functions and in the period; refine"""
from refdata import *
h,x,H,XL=load_thr(); ln=np.load('sol/lines_thr.npz')['ln']
rng=np.random.default_rng(1); T=3.445452402
for sz in (0.,.01,.01,.05):
    s=Two(16,ln=ln,xm=.4); u=from_h(s,h,x,H,XL)
    if sz:
        dec=np.exp(-.5*np.arange(16)); 
        for sl,A in ((s.iA,1.),(s.iB,1.)): m=abs(u[sl]).max(); u[sl]+=sz*m*rng.standard_normal(32)*np.r_[dec,dec]
        u[s.iN]+=sz*u[32]*rng.standard_normal(31)*np.r_[dec,dec[1:]]; u[-1]*=1+sz*rng.choice([-1,1])
    print('start error',sz,'P0 %.5f'%(2*u[-1]),'initial residual %.2e'%np.linalg.norm(s.res(u)))
    u,tr,ok=s.newton(u,verb=sz==.05)
    for K in (16,24,32,48):
        if K>16:
            u=s.resample(u,K); s=Two(K,ln=ln,xm=.4); u,tr,ok=s.newton(u,verb=False)
        i=s.info(u); print('  K',K,ok,'res %.2e'%tr[-1][0],'P %.10f'%i['P'],'P-known %.1e'%(i['P']-T),{k:float('%.7g'%v) for k,v in i.items()},flush=True)
        if sz and K==24: break
    if not sz: np.savez('sol/thr_two.npz',u=u,K=K,ln=ln,xm=.4)
