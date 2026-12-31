"""Final data for the solutions of our model (D=4) and neighbors: refinement, residual on an independent grid, cone data, smooth exterior, modes."""
from dss import *; import sys,json,os; sys.path.insert(0,'../smooth_naked')
def residual(p,u,q):
    """residual of the evolution equation on the finer grid q of the interpolated solution of p, plus an independent check of the wave equation in phi and of the (uu) constraint"""
    v=resample(p,u,q); R=q.F(v).reshape(q.nt,q.nx); h=v[:q.n].reshape(q.nt,q.nx); o=q.o;N=o.N
    b,g,gb=geo(o,h); phi=h-o.x*b; g1=gb[:,-1:]; P=1/v[q.n]
    # independent check: mass flux along ingoing rays, m_u-(gb/2)m_r=-r^2(phi_u-(gb/2)phi_r)^2/g, m=r(1-gb/g)/2 (not used by the solver)
    pt=(q.Dt@phi)/P; px=phi@o.D.T; F=gb/g; Ft=(q.Dt@F)/P; Fx=F@o.D.T
    full=np.r_[F,F]; n=len(full); k=np.fft.fftfreq(n,1/n); k[abs(k)==n/2]=0; Ft=np.real(np.fft.ifft(2j*np.pi*k[:,None]*np.fft.fft(full,axis=0),axis=0))[:q.nt]/P
    Du=lambda f_t,f_x:(f_t+o.x*f_x)*g1/2                   # r_c d_u at fixed r
    pu=Du(pt,px); Fu=Du(Ft,Fx); con=-o.x*Fu/2-gb/4*o.x**2*F*px**2+o.x**2*(pu-gb/2*px)**2/g; return abs(R).max(),con,(Fu,o.x,pu,g,F,px)
def exterior(p,u):
    from ext import Cone,ext
    h=u[:p.n].reshape(p.nt,p.nx); b,g,gb=geo(p.o,h); n=2*p.nt; ph=h-p.o.x*b; pc=np.r_[ph[:,-1],-ph[:,-1]]; P=1/u[p.n]; k=np.fft.fftfreq(n,1/n)*2j*np.pi/P; k[n//2]=0; ze=-np.real(np.fft.ifft(k*np.fft.fft(pc))); c=Cone(ze,P); th=np.r_[b[:,-1],-b[:,-1]]; a=np.r_[(g/gb)[:,-1]-1]
    r=ext(c); return dict(mean_a_cone=c.ab,mean_a_interior=float(a.mean()),th_diff=float(abs(th-c.th).max()),thmax=float(abs(c.th).max()),result=r[0],s_end=float(r[1]),mu_ext=float(r[2]),a_future_cone=float(r[3]['aFC']))
if __name__=='__main__':
    z=np.load('sol/thr_raw.npz'); q=Prob(int(z['nt']),int(z['nx'])); u=z['u']; rows=[]
    for g in ((24,48),(32,64),(48,64),(48,80),(64,96)):
        p=Prob(*g); v,r,ok=p.newton(resample(q,u,p),tol=1e-11,it=30); w,l=floquet(p,v); i=info(p,v); fine=Prob(g[0]+16,g[1]+16); R,con,_=residual(p,v,fine)
        d=dict(model='real massless scalar, D=4',cls='alt',nt=g[0],nx=g[1],ok=bool(ok),newton_residual=float(r),residual_fine_grid=float(R),mass_flux_residual=float(abs(con).max()),**{k:float(x) for k,x in i.items()},multipliers=[str(np.round(x,5)) for x in w[:6]],rates=[round(float(x),5) for x in l[:6]]); rows.append(d); print(json.dumps(d),flush=True)
    e=exterior(p,v); print(json.dumps(e)); h=v[:p.n].reshape(p.nt,p.nx); hc=np.r_[h[:,0],-h[:,0]]; c=np.fft.fft(hc)/len(hc)
    np.savez('sol/threshold.npz',u=v,nt=g[0],nx=g[1],D=4,alt=True,P=1/v[p.n],t=np.arange(2*g[0])/(2*g[0])/v[p.n],x=p.o.x,h=np.r_[h,-h],center=hc,center_fourier=c); json.dump(dict(rows=rows,exterior=e),open('data/threshold_final.json','w'),indent=1)
