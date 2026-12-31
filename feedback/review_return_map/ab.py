"""Independent check of identities A, B, Lemma 1(i) and the nonlinear map for solution 1. Own right side from h_t=(B-x)h_x+(G-B)theta/x (Gauss quadrature, no code of return_map/),
RK4 in time, Jacobian by complex step. usage ab.py nt nx [nonlin]"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np, resource
nt,nx=map(int,sys.argv[1:3]); D=os.path.dirname(os.path.abspath(__file__))
u=np.load(D+'/../r1_cert/sol_s1_%d_%d.npz'%(nt,nx))['u']; H=.5/u[-1]; hb=u[:-1].reshape(nt,nx)
k=np.arange(nx); x=(1-np.cos(np.pi*k/(nx-1)))/2; C=np.polynomial.chebyshev; V=C.chebvander(2*x-1,nx-1); Vi=np.linalg.inv(V)
Dx=2*np.array([C.chebval(2*x-1,C.chebder(np.eye(nx)[j])) if j else 0*x for j in range(nx)]).T@Vi
q,w=np.polynomial.legendre.leggauss(nx); q=(1+q)/2; w=w/2
A=np.array([w@(C.chebvander(2*y*q-1,nx-1)@Vi) for y in x])          # mean over [0,x]
xi=np.r_[0,1/x[1:]]; I=np.eye(nx)
def F(h):
    """h (...,nx)"""
    th=h-h@A.T; e=th*th*xi; J=(e@A.T)*x; E=np.exp(J-J[...,-1:]); g1=(E@A.T)[...,-1:]; G=E/g1; B=G@A.T
    return (B-x)*(h@Dx.T)+(G-B)*th*xi
def geo(h):
    th=h-h@A.T; e=th*th*xi; J=(e@A.T)*x; E=np.exp(J-J[...,-1:]); g1=(E@A.T)[...,-1:]; return th[...,-1],1/g1[...,0]-1,(h@A.T)[...,-1]   # theta, a, phi on C
om=np.pi/H; kk=np.fft.fftfreq(2*nt,1/(2*nt)); c=np.fft.fft(np.r_[hb,-hb],axis=0)/(2*nt); c[abs(kk)==nt]=0
bg=lambda t:np.real(np.exp(1j*om*np.multiply.outer(t,kk))@c); bgt=lambda t:np.real((1j*om*kk*np.exp(1j*om*np.multiply.outer(t,kk)))@c)
ns=64; sub=int(np.ceil(H/ns*nx*nx*.35)); dt=H/ns/sub; ep=1e-30
print('nt nx',nt,nx,'H %.5f'%H,'background residual %.1e'%max(abs(bgt(t)-F(bg(t))).max() for t in np.linspace(0,H,31)),'steps',ns*sub)
Lin=lambda t,M:np.imag(F(bg(t)+1j*ep*M))/ep                        # M rows = perturbations
seg=[]
for i in range(ns):
    M=I.copy()
    for j in range(sub):
        t=(i*sub+j)*dt; k1=Lin(t,M); k2=Lin(t+dt/2,M+dt/2*k1); k3=Lin(t+dt/2,M+dt/2*k2); k4=Lin(t+dt,M+dt*k3); M=M+dt/6*(k1+2*k2+2*k3+k4)
    seg.append(M.T)
S=I.copy()
for E_ in seg: S=E_@S
S=-S; wv,Vr=np.linalg.eig(S); o=np.argsort(-abs(wv)); wv=wv[o]; Vr=Vr[:,o]; Ul=np.linalg.inv(Vr); rate=np.log(abs(wv))/H
ts=np.linspace(0,H,ns+1); hs=bg(ts); th,a,ph=geo(hs)
zeta=-np.array([(bgt(t)@A.T)[-1] for t in ts]); mean=lambda f:np.trapezoid(f,ts)/H; kap=mean(a)
print('kappa %.5f <zeta^2> %.5f <zeta^2/a> %.6f 1-kappa %.5f rates'%(kap,mean(zeta**2),mean(zeta**2/a),1-kap),np.round(rate[:7],4),'args/pi',np.round(np.angle(wv[:7])/np.pi,3))
mu=a/(1+a); print('mass passed: 1-flux/E(0) = %.6f, e^-H = %.6f'%(1-np.trapezoid(np.exp(-ts)*.5*(1-mu)*zeta**2,ts)/(mu[0]/2),np.exp(-H)))
def modes(kq):
    lam=rate[kq]; d=[Vr[:,kq].real]; l=[None]*(ns+1); l[ns]=Ul[kq].real
    for i in range(ns): d.append(seg[i]@d[-1])
    for i in range(ns-1,-1,-1): l[i]=l[i+1]@seg[i]
    g=np.exp(-lam*ts)[:,None]; return lam,np.array(d)*g,np.array(l)/g
qf=lambda h,d:np.imag(geo(h+1j*ep*d)[1])/ep/(1+geo(h)[1])
for kq in (0,1):
    lam,d,l=modes(kq); q=qf(hs,d); dph=np.imag(geo(hs+1j*ep*d)[2])/ep
    # delta zeta = -(d/dt)(delta phi): from the linear flow itself
    dz=np.array([-(Lin(t,d[i][None])[0]@A.T)[-1] for i,t in enumerate(ts)])
    lamA=(mean((1+a)*q*q)-mean(2*zeta*dz*q))/mean(q*q); nz=int((q[1:]*q[:-1]<0).sum())
    Def=np.array([Lin(t,hs[i][None])[0]-F(hs[i]) for i,t in enumerate(ts)]); Al=(l*hs).sum(1); Bl=(l*Def).sum(1); s=np.sign(mean(Al))
    print('mode rate %.4f | A: %.4f (zeros of q %d%s) | B: %.4f, l(h)/mean in [%.2f,%.2f], l(D)/mean l(h) in [%.2f,%.2f]'%(lam,lamA,nz,'' if nz else ', marginal loss %.4f, 1+kappa-loss %.4f'%(mean(2*zeta*dz/q),1+kap-mean(2*zeta*dz/q)),mean(Bl)/mean(Al),(Al/mean(Al)).min(),(Al/mean(Al)).max(),(Bl/mean(Al)).min(),(Bl/mean(Al)).max()))
    if kq==1:
        b=np.r_[0,np.cumsum((1-a[1:]+1-a[:-1])/2*np.diff(ts))]-(1-kap)*ts; p=np.exp(b)*(th**2-zeta**2); cc=q@p/(p@p); p2=np.exp(b)*(th**2-a); c2=q@p2/(p2@p2)
        print('Lemma 1(i): misfit with theta^2-zeta^2 %.1e, with theta^2-a %.1e; range of theta^2-zeta^2 [%.3f,%.3f]'%(abs(q-cc*p).max()/abs(q).max(),abs(q-c2*p2).max()/abs(q).max(),(th**2-zeta**2).min(),(th**2-zeta**2).max()))
if len(sys.argv)>3:
    from scipy.integrate import solve_ivp
    for phase in (0,.5):
        h=bg(phase*H); h=h-h[0]; o=[]
        for s in (.5,.7,.96,.98,.99,1.,1.01):
            z=solve_ivp(lambda t,y:F(y),(0,H),s*h,method='LSODA',rtol=1e-9,atol=1e-11).y[:,-1]; m=lambda y:1-1/(1+geo(y)[1]); o.append('%.2f:%.3e'%(s,m(z)*np.exp(-H)/m(s*h)))
        print('retained fraction, phase %.1f:'%phase,' '.join(o))
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
