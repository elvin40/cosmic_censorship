"""Validation: threshold solution from its center function, unperturbed and perturbed."""
from guess import *
p=Prob(8,12); r=np.random.default_rng(0); u=np.r_[r.normal(size=p.n)*.3,.3]; R,J=p.F(u,True); d=r.normal(size=len(u)); e=1e-6; print('Jacobian check',abs((p.F(u+e*d)-p.F(u-e*d))/2/e-(J@d)[:p.n]).max())
hc=thr_center(480); np.save('thr_center480.npy',hc); c=np.fft.fft(hc)/480; print('center harmonics 1,3,5..',np.round(2*abs(c[1:20:2]),6))
q=Prob(24,24); u=from_center(q,hc,P0); u,rr,ok=q.newton(u,tol=1e-10,verb=True); print(ok,info(q,u))
for nt,nx in ((16,16),(32,32),(48,40),(64,48)):
    p=Prob(nt,nx); v,rr,ok=p.newton(resample(q,u,p),tol=1e-10); print(nt,nx,ok,rr,info(p,v)); w,l=floquet(p,v); print(np.round(w[:7],5),np.round(l[:7],5),flush=True)
np.savez('sol/thr_raw.npz',u=v,nt=p.nt,nx=p.nx)
p=Prob(16,16)
for amp in (.05,.1,.2,.4,.6,.8):
    oks=[]
    for s in range(20):
        r=np.random.default_rng(s); U=np.arange(480)*P0/480; dc=sum(r.normal()*np.cos(k*2*np.pi*U/P0)+r.normal()*np.sin(k*2*np.pi*U/P0) for k in (1,3,5)); dc*=amp*abs(hc).max()/abs(dc).max(); g=from_center(p,hc+dc,P0*(1+amp*r.uniform(-.5,.5)),L=12.)
        if g is None: oks.append('none'); continue
        v,rr,ok=p.newton(g,tol=1e-9); oks.append(round(1/v[p.n],4) if ok else 'x')
    print('perturbation',amp,oks,flush=True)
