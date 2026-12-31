"""Direct check of every law on a stored example, by integration at resolution independent of the construction; prints Fourier data."""
import sys,numpy as np; import model4 as M; from scipy.integrate import solve_ivp
for fn in sys.argv[1:]:
    z=np.load(fn); f0,f1=M.interp(z['P0']),M.interp(z['b']); ze=z['ze']; a,th,J,ph=M.bg(ze); q=z['cq']*np.log(1+a); wh=z['wh']; w1=M.d(wh); R=w1[:,0]*wh[:,1]-w1[:,1]*wh[:,0]; S=ze**2-a+(th-ze)*M.d(J); wc=(S/R)[:,None]*wh+((q-(th-ze)*J)/R)[:,None]*w1
    A,Z,TH,PH,CH=[M.interp(v) for v in (a,ze,th,ph,np.c_[th-ze,th+ze,wc])]; om=lambda u,v:u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2]; rg=np.random.default_rng(5)
    def L(t,e,x): P=(f0(t)+e*f1(t))@x[1:]; return np.r_[x[1]+P[0],x[1]-P[0],x[2:]+M.Jm@P[1:]]
    m1=mq=0.
    for t in rg.uniform(0,M.H,12):
        u,v=rg.normal(size=(2,4)); 
        for e in (0,.37,1): lu,lv=L(t,e,u),L(t,e,v); m1=max(m1,abs(om(lu,v)+om(u,lv)-2*om(u,v)+u[0]*lv[0]-v[0]*lu[0]))
        qf=lambda s,x:(TH(s)+Z(s))*x[0]-om(x,CH(s)); d=1e-4; so=solve_ivp(lambda s,x:L(s,1.,x),(t-d,t+d),u,rtol=1e-12,atol=1e-13,t_eval=(t-d,t,t+d)).y.T
        dq=(qf(t+d,so[2])-qf(t-d,so[0]))/(2*d); mq=max(mq,abs(dq-(1+A(t))*qf(t,so[1])+2*Z(t)*(-L(t,1.,so[1])[0])))
    t=np.linspace(0,M.H,777); print(fn,'omega law %.0e | response law %.0e | min eig P0 %.3g max eig b %.2g (off-grid times)'%(m1,mq,min(np.linalg.eigvalsh(f0(s))[0] for s in t),max(np.linalg.eigvalsh(f1(s))[-1] for s in t)))
    c=np.fft.fft(ze)/M.N; print('   zeta: %.6f cos t %+.6f cos 3t %+.6f sin 3t'%(2*c[1].real,2*c[3].real,-2*c[3].imag))
