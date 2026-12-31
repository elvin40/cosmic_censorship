"""The selected form on many phases: Q=<h_x,p>^2-c2 N(h_x)N(p) modulo V_x, w=x^a1 (X^2/(1+X^2))^((a0-a1)/2)(1-x)^be. Per phase: W with the best c2, the interval of c2 with W>0, theta(t,1), number of zeros of theta. Q on the exact solutions h_t, V (label C; NOQ=1: no quotient, V must then be outside).
usage: phases.py name m K a0 a1 g be"""
from fixed import *
nm,m,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); q=tuple(float(v) for v in sys.argv[4:8])+(0.,); b=Bg(nm); assert b.n%K==0; SG=segs(b,K); Bs=splines(b,m); NQ=bool(os.environ.get('NOQ')); R=[]; gs=np.exp(np.linspace(-7,-.02,57))
for k in range(K):
    S=np.eye(b.N)
    for r in range(K): S=SG[(k+r)%K]@S
    f=b.f(k/K); f2=dict(f); 
    if NQ: f2['Vx']=np.zeros(b.N); f2['Vx'][0]=1e-30
    if NQ:
        w=np.r_[0,weight(b,f,q)[0]]; r=np.sqrt(b.Q*w); Z=r[:,None]*Bs; Uq,sv,Vt=np.linalg.svd(Z,full_matrices=False); kp=sv>1e-6*sv[0]; T=Vt[kp].T/sv[kp]; Q0=Uq[:,kp]; S1=r[:,None]*(S@(Bs@T)); Sg=S1.T@S1; nrm=lambda c:(r*c)/np.linalg.norm(r*c)
    else: r,Q0,S1,Sg,nrm=setup(b,S,Bs,f,q)
    u=nrm(f['hx']); ev=np.linalg.eigvals(Q0.T@S1); ev=ev[np.argsort(-abs(ev))]; top=max(2*np.log(abs(ev[0]))+3,8.); lm=np.linspace(top-2*3.6*b.H-6,top,200); W=[width(None,Sg,S1.T@u,Q0.T@u,[g],lm)[:2] for g in gs]; ok=np.array([x[0]>=0 for x in W]); j=int(np.argmax([x[0] for x in W])); th=f['th'][1:]; z=int((th[1:]*th[:-1]<0).sum()); ht=b.o.D@b.o.rhs(f['h'][None])[0]
    cs=abs(u@nrm(ht)) if np.ptp(ht)>1e-6 else 0; cV=abs(nrm(f['hx'])@nrm(f['Vx'])) if NQ else np.nan
    R.append((W[j][0],gs[ok].min() if ok.any() else np.nan,gs[ok].max() if ok.any() else np.nan,W[j][1]/b.H)); print('%s phase %.3f theta_C %+.2f zeros %d | W %.2f rate>= %.2f best c2 %.3f c2 in [%.4f,%.3f] | cos2(h_t) %.3f cos2(V) %.3f'%(nm,k/K,f['th'][-1],z,W[j][0],W[j][1]/b.H,gs[j],R[-1][1],R[-1][2],cs**2,cV**2),flush=True)
R=np.array(R); print('SUMMARY',nm,'H %.2f'%b.H,q,'phases',K,'splines',m,'leading multipliers',np.round(ev[:3]*b.sg,4),'rates',np.round(np.log(abs(ev[:3]))/b.H,3),'| W min %.2f max %.2f, phases with W>0: %d, smallest upper end of c2 %.3f, largest lower end %.4f'%(R[:,0].min(),R[:,0].max(),(R[:,0]>=0).sum(),np.nanmin(R[:,2]),np.nanmax(R[:,1])),flush=True)
