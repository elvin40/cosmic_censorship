"""Pointwise ratios rho=dtheta/m, chi=dkappa/m (kappa=-zeta), eta=k/m (k=-b) of a perturbation in the label with psi'=psi-c V, c=gam(t) q(psi).
check(): the four exact equations of the report on the leading mode.  major(): linear bound (absolute values of the coefficients) for the widths around the mode on x>=x_i(t)=g rho_c(t)."""
from gauge2 import *
from scipy.ndimage import gaussian_filter1d as gf
class R:
    def __init__(o,nm,g,nx=500,off=.0,sm=.12):
        c,i,U=path(nm); s=c.s; n=c.n; o.c,o.n,o.dt=c,n,c.H/n; dt=o.dt; lam=np.log(abs(c.w[0]))/c.H; K=o.K=[(i+j)%n for j in range(n+1)]; rc=c.rc[K]; o.xi=np.minimum(g*rc,.98); xs=o.x=np.geomspace(o.xi.min()*.9,1,nx); l=o.l=np.log(xs); ev=s.o.ev(xs); hx=s.o.D; F={q:[] for q in 'th ka a B sg m mV t tV kh khV'.split()}
        for j,k in enumerate(K):
            B=s.B[k]; a=s.G[k]/B-1; th=s.th[k]; f=-(B*th)*s.o.xi; ze=(s.o.I@f)/B; Rk=c.Rm(k); z=lambda m,t:-(s.o.I@((B*(t+(1+a)*ze*m))*s.o.xi))/B; u=U[j]*np.exp(-lam*j*dt); v=c.shift(k); mu,mv=Rk@u,Rk@v; tu,tv=s.Th@u,s.Th@v
            for q,w in dict(th=th,ka=-ze,a=a,B=B,sg=s.x*(hx@s.hs[k]),m=mu,mV=mv,t=tu,tV=tv,kh=-z(mu,tu),khV=-z(mv,tv)).items(): F[q].append(ev@w)
        for q in F: F[q]=np.array(F[q])
        sg=np.sign(F['m'][:,-1:]); [F.__setitem__(q,F[q]*sg) for q in ('m','t','kh')]; o.F=F; o.q=F['m'][:,-1].copy(); o.lam=lam; o.t=.6+off+dt*np.arange(n+1); o.mask=xs[None]>=o.xi[:,None]
        A=np.where(o.mask&(F['mV']>0),F['m']/np.where(F['mV']>0,F['mV'],1),np.inf).min(1)/o.q; Lo=np.where(o.mask&(F['mV']<0),F['m']/np.where(F['mV']<0,F['mV'],-1),-np.inf).max(1)/o.q; o.lo,o.hi=np.maximum(Lo,-20),np.minimum(A,20); g0=o.lo+.5*(o.hi-o.lo)
        P=g0[:-1]; P=np.r_[P,P[:1]]; o.gam=gf(P[:-1],sm/dt,mode='wrap'); o.gam=np.r_[o.gam,o.gam[:1]]
        # project into the interval, then smooth again
        for _ in range(60): e=.2*(o.hi-o.lo); o.gam=np.clip(o.gam,o.lo+e,o.hi-e); y=gf(o.gam[:-1],sm/dt/3,mode='wrap'); o.gam=np.r_[y,y[:1]]
        o.inside=((o.gam>o.lo)&(o.gam<o.hi)).all(); gd=np.gradient(np.r_[o.gam[-4:-1],o.gam,o.gam[1:4]],dt)[3:-3]; o.gd=gd
        cq=(o.gam*o.q)[:,None]; o.m,o.tau,o.kh=F['m']-cq*F['mV'],F['t']-cq*F['tV'],F['kh']-cq*F['khV']; aC=F['a'][:,-1]; kC=F['ka'][:,-1]; k1=(gd+2*aC*o.gam)*o.q-2*o.gam*kC*F['kh'][:,-1]
        w=(1+F['a'])*o.m; C=np.concatenate([np.zeros((n+1,1)),np.cumsum(.5*(w[:,1:]+w[:,:-1])*np.diff(l),1)],1); o.k=k1[:,None]+C[:,-1:]-C; F['Tth']=F['sg']-F['th']+F['a']*F['th']-F['ka']; F['P2']=F['th']**2-F['ka']**2
        o.A1=-2*o.gam*kC; o.rho,o.chi,o.eta=o.tau/o.m,o.kh/o.m,o.k/o.m
    def check(o):
        F=o.F; x=o.x; l=o.l; dt=o.dt; u=np.exp(o.lam*0); ok=o.mask[1:-1]&(o.x>o.xi[1:-1,None]*1.05)&(o.x<.98)
        Dd=lambda f:(f[2:]-f[:-2])/(2*dt)+o.lam*f[1:-1]-(F['B'][1:-1]-x)*np.gradient(f[1:-1],l,axis=1)/x
        r1=Dd(o.tau)-(F['B']/x*(F['a']*o.tau-o.kh+(1+F['a'])*F['th']*o.m-o.k*F['Tth']))[1:-1]; r2=Dd(o.m)-(F['B']/x*((1+F['a'])*o.m-2*F['ka']*o.kh-o.k*F['P2']))[1:-1]; r3=np.gradient(o.kh,l,axis=1)-(o.tau-F['a']*o.kh-(1+F['a'])*F['ka']*o.m); s=lambda r,f:np.sqrt((r[ok]**2).mean()/(f[1:-1][ok]**2).mean()); print('   relative residuals: D tau %.1e  D m %.1e  L kappa %.1e | label inside the interval of positive m: %s'%(s(r1,o.tau*F['B']/x),s(r2,o.m*F['B']/x),np.sqrt((r3[1:-1][ok]**2).mean()/(o.kh[1:-1][ok]**2).mean()),o.inside),flush=True)
    def major(o,j0,w0,wi,reg=None):
        """w0: width of rho at step j0; wi: width of chi at x_i. returns width of rho after one half period (max over x>=1.05 x_i relative) and the history"""
        F=o.F; x,l,dt=o.x,o.l,o.dt; dl=np.diff(l); w=np.full(len(x),w0)*1.; H=[]
        for q in range(o.n):
            j=(j0+q)%o.n; f=lambda y:F[y][j]; th,ka,a,B=f('th'),f('ka'),f('a'),f('B'); rh,ch,et=o.rho[j],o.chi[j],o.eta[j]; i0=np.argmax(o.mask[j]); sl=slice(i0,None)
            G=np.r_[0,np.cumsum(.5*((1-2*th*rh)[i0+1:]+(1-2*th*rh)[i0:-1])*dl[i0:])]; h=abs(1-2*th*ch)[sl]*w[sl]*np.exp(-G); wc=np.exp(G)*(wi+np.r_[0,np.cumsum(.5*(h[1:]+h[:-1])*dl[i0:])])
            E=np.r_[0,np.cumsum(.5*((2*th*rh-1-a)[i0+1:]+(2*th*rh-1-a)[i0:-1])*dl[i0:])]; E=E[-1]-E; h=2*abs(th*et)[sl]*w[sl]*np.exp(-E); I=np.r_[0,np.cumsum(.5*(h[1:]+h[:-1])*dl[i0:])]; we=np.exp(E)*(abs(o.A1[j])*wc[-1]+I[-1]-I)
            d=(B/x)[sl]*((-1+2*ka*ch+et*f('P2'))[sl]*w[sl]+abs(2*ka*rh-1)[sl]*wc+abs(rh*f('P2')-f('Tth'))[sl]*we); H.append((w[sl].max(),wc.max(),we.max(),w[-1])); wn=w.copy(); wn[sl]=w[sl]+dt*d; xb=np.minimum(x+(B-x)*dt,1.); w=np.interp(np.log(xb),l,np.maximum(wn,0)); w[:i0]=w[i0]
        return w,np.array(H)
if __name__=='__main__':
    for nm in sys.argv[1].split(','):
        for g in (float(v) for v in sys.argv[2].split(',')):
            o=R(nm,g); o.check(); j0=int(round(.1/o.dt)); f=o.F; mk=o.mask
            print(nm,'x_i=%.2f rho_c'%g,'ranges for the mode on x>=x_i, all times: 2 th rho %.2f..%.2f, eta %.1f..%.1f'%((2*f['th']*o.rho)[mk].min(),(2*f['th']*o.rho)[mk].max(),o.eta[mk].min(),o.eta[mk].max()))
            for w0,wi in ((1,0),(0,1)):
                w,H=o.major(j0,w0,wi); t=o.t[(j0+np.arange(o.n))%o.n]; print('   unit width %s: rho width after H max %.3g, at C %.3g | largest over time %.3g at t %.2f | history (time:max rho) '%('rho(t0)' if w0 else 'chi(x_i,t)',w[o.mask[j0]].max(),w[-1],H[:,0].max(),t[H[:,0].argmax()]),' '.join('%.1f:%.2g'%(t[k],H[k,0]) for k in range(0,o.n,o.n//14)),flush=True)
