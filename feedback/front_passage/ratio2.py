"""Pointwise ratios rho=dtheta/m, chi=dkappa/m (kappa=-zeta), eta=k/m (k=-b), label with k(x_g(t))=0, x_g=max(zero of theta while it is in (0,1), g rho_c). Mode: psi'=u-cV with c(t) from the periodic ODE of gauge2.py.
check(): exact equations on the leading mode.  major(): linear bound (absolute values of the couplings) for widths around the mode on x>=x_i(t) (limit). usage: names g,..."""
from gauge2 import *
def limit(c,K,g,dt):
    """x_i(t)=smallest curve >= g rho_c with dx_i/dt >= x_i-B(x_i): no ingoing ray enters x>=x_i through x_i"""
    s=c.s; n=len(K)-1; y=g*c.rc[K[0]]
    for lap in range(3):
        o=[y]
        for j in range(n): B=(s.o.ev(np.array([y]))@s.B[K[j]])[0]; y=max(min(.97,g*c.rc[K[j+1]]),min(.97,y+dt*(y-B))); o.append(y)
    return np.array(o)
class R:
    def __init__(o,nm,g,nx=500,gx=None,rule='f'):
        c,i,U=path(nm); s=c.s; n=c.n; o.c,o.n,o.dt=c,n,c.H/n; dt=o.dt; lam=o.lam=np.log(abs(c.w[0]))/c.H; K=o.K=[(i+j)%n for j in range(n+1)]; fl=np.array([c.sg0 if i+j>=n else 1. for j in range(n+1)]); rc=o.rc=c.rc[K]; o.xi=limit(c,K,g,dt); xs=o.x=np.geomspace(o.xi.min()*.9,1,nx); l=o.l=np.log(xs); ev=s.o.ev(xs); F={q:[] for q in 'th ka a B sg m mV t tV kh khV'.split()}
        for j,k in enumerate(K):
            B=s.B[k]; a=s.G[k]/B-1; th=fl[j]*s.th[k]; ze=-(s.o.I@((B*th)*s.o.xi))/B; Rk=fl[j]*c.Rm(k); z=lambda m,t:-(s.o.I@((B*(t+(1+a)*ze*m))*s.o.xi))/B; u=U[j]*np.exp(-lam*j*dt); v=fl[j]*c.shift(k); mu,mv=Rk@u,Rk@v; tu,tv=s.Th@u,s.Th@v
            for q,w in dict(th=th,ka=-ze,a=a,B=B,sg=fl[j]*s.x*(s.o.D@s.hs[k]),m=mu,mV=mv,t=tu,tV=tv,kh=-z(mu,tu),khV=-z(mv,tv)).items(): F[q].append(ev@w)
        for q in F: F[q]=np.array(F[q])
        s0=np.sign(F['m'][0,-1]); [F.__setitem__(q,F[q]*s0) for q in ('m','t','kh')]; o.F=F; o.t=.6+dt*np.arange(n+1); o.mask=xs[None]>=o.xi[:,None]; o.s0=s0
        th=F['th']; xf=np.array([(lambda z: xs[z[-1]] if len(z) else 0.)(np.where(t[1:]*t[:-1]<0)[0]) for t in th]); o.xf=xf; xg=(np.maximum(xf,o.xi) if rule=='f' else np.minimum(1.,np.maximum(o.xi,(gx or g)*rc))); y=np.log(xg); o.xg=xg; o.lg=y
        cum=lambda f:np.concatenate([np.zeros((n+1,1)),np.cumsum(.5*(f[:,1:]+f[:,:-1])*np.diff(l),1)],1); Cm,CV=cum((1+F['a'])*F['m']),cum((1+F['a'])*F['mV']); at=lambda C:np.array([np.interp(y[j],l,C[j]) for j in range(n+1)]); Qm,QV=Cm[:,-1]-at(Cm),CV[:,-1]-at(CV); P=1-F['a'][:,-1]-lam+QV; cc=0.
        for r in range(15):
            C=[cc]
            for j in range(n): cc=((1+P[j]*dt/2)*cc-dt/2*(Qm[j]+Qm[j+1]))/(1-P[j+1]*dt/2); C.append(cc)
        o.cc=np.array(C); q=o.cc[:,None]; o.m,o.tau,o.kh=F['m']-q*F['mV'],F['t']-q*F['tV'],F['kh']-q*F['khV']; Cn=cum((1+F['a'])*o.m); o.k=at(Cn)[:,None]-Cn; F['Tth']=F['sg']-F['th']+F['a']*F['th']-F['ka']; F['P2']=F['th']**2-F['ka']**2
        o.pos=(o.m[o.mask]>0).all(); o.rho,o.chi,o.eta=o.tau/o.m,o.kh/o.m,o.k/o.m
    def check(o):
        F=o.F; x=o.x; l=o.l; dt=o.dt; ok=o.mask[1:-1]&(o.x>o.xi[1:-1,None]*1.05)&(o.x<.98); s=lambda r,f:np.sqrt((r[ok]**2).mean()/(f[1:-1][ok]**2).mean()); Dd=lambda f:(f[2:]-f[:-2])/(2*dt)+o.lam*f[1:-1]-((F['B']-x)*np.gradient(f,l,axis=1)/x)[1:-1]
        r1=Dd(o.tau)-(F['B']/x*(F['a']*o.tau-o.kh+(1+F['a'])*F['th']*o.m-o.k*F['Tth']))[1:-1]; r2=Dd(o.m)-(F['B']/x*((1+F['a'])*o.m-2*F['ka']*o.kh-o.k*F['P2']))[1:-1]; r3=(np.gradient(o.kh,l,axis=1)-(o.tau-F['a']*o.kh-(1+F['a'])*F['ka']*o.m))[1:-1]
        return '   residuals relative to B f/x: D tau %.1e  D m %.1e  L kappa %.1e | m>0 on x>=x_i: %s'%(s(r1,o.tau*F['B']/x),s(r2,o.m*F['B']/x),s(r3,o.kh),o.pos)
    def major(o,j0,w0,wi,hist=False):
        F=o.F; x,l,dt=o.x,o.l,o.dt; dl=np.diff(l); w=np.full(len(x),w0)*1.; H=[]; cu=lambda f:np.r_[0,np.cumsum(.5*(f[1:]+f[:-1])*dl)]
        for q in range(o.n):
            j=(j0+q)%o.n; f=lambda y:F[y][j]; th,ka,a,B=f('th'),f('ka'),f('a'),f('B'); rh,ch,et=o.rho[j],o.chi[j],o.eta[j]; i0=np.argmax(o.mask[j]); ms=o.mask[j]*1.; vi=wi[j] if np.ndim(wi) else wi
            G=cu((1-2*th*rh)*ms); G=G-G[i0]; J=cu(abs(1-2*th*ch)*w*np.exp(-G)*ms); wc=np.exp(G)*(vi+J-J[i0]); E=cu((1+a-2*th*rh)*ms); J=cu(2*abs(th*et)*w*np.exp(-E)*ms); we=np.exp(E)*abs(J-np.interp(o.lg[j],l,J))
            d=(B/x)*((-1+2*ka*ch+et*f('P2'))*w+abs(2*ka*rh-1)*wc+abs(rh*f('P2')-f('Tth'))*we); H.append(w[i0:].max()); wn=np.maximum(np.where(ms>0,w+dt*d,0),0); wn[:i0]=wn[i0]; xb=np.minimum(x+(B-x)*dt,1.); w=np.interp(np.log(xb),l,wn)
        return w,np.array(H)
if __name__=='__main__':
    for nm in sys.argv[1].split(','):
        for g in (float(v) for v in sys.argv[2].split(',')):
            o=R(nm,g); print(nm,'x_i = %.1f rho_c'%g,o.check()); j0=int(round(.1/o.dt)); f=o.F; mk=o.mask
            if not o.pos: continue
            print('   mode on x>=x_i: 2 th rho %.2f..%.2f, |chi| max %.1f, |eta| max %.1f'%((2*f['th']*o.rho)[mk].min(),(2*f['th']*o.rho)[mk].max(),abs(o.chi[mk]).max(),abs(o.eta[mk]).max()))
            for w0,wi in ((1,0),(0,1)):
                w,H=o.major(j0,w0,wi); t=o.t[(j0+np.arange(o.n))%o.n]; print('   unit width of %s: width of rho after H %.3g (at C %.3g) | time:max '%('rho(t0)' if w0 else 'chi(x_i)',w[o.mask[j0]].max(),w[-1]),' '.join('%.1f:%.2g'%(t[k],H[k]) for k in range(0,o.n,o.n//14)),flush=True)
