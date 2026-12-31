"""Characteristic grid on 0<=x<=1 (nodes move with the ingoing rays), core response kernels and outer widths. Second order (trapezoidal rule along rays and in x).
Class G(nm,g,ref,start): fields F[q][j,k] at time step j, ray k. Rays are numbered by the time of arrival at x_i(t)."""
from base import *; XM=.95     # upper limit of x_i
class G:
    def __init__(o,nm,g,ref=1,start=0,gfun=None,gam=None):
        c=o.c=bgrd(nm,ref); s=c.s; n=o.n=c.n; dt=o.dt=c.H/n; o.nm,o.g=nm,g; i,R,w=traj(c); o.i=i; o.H=c.H; o.w=w; o.lam=np.log(abs(w[0]))/c.H; o.U=R[:,:,start]
        # background at half steps over one half period from t0, B even
        sig=(i/n+np.arange(2*n)/(2*n)); w_=np.floor(sig+1e-12).astype(int); hs=np.vstack([c.at(np.array([v-q])) for v,q in zip(sig,w_)]); th,GG,B=s.o.fields(hs); fl=np.where(w_>0,c.sg0,1.)[:,None]; o.thn=np.vstack([th*fl,c.sg0*th[:1]*fl[:1]]); o.Gn=np.vstack([GG,GG[:1]]); o.Bn=np.vstack([B,B[:1]]); hx=hs@s.o.D.T*fl; o.sgn=np.vstack([hx,c.sg0*hx[:1]])*s.x; BB=lambda q:o.Bn[q%(2*n)]
        rc=np.r_[np.roll(c.rc[:-1],-i),c.rc[i]]; o.rc=rc; gr=(lambda j:min(XM,g*rc[j%n])) if gfun is None else (lambda j:gfun(o,j%n))
        ev=lambda x:evm(s.o,np.clip(x,0,1)); v=lambda q,x:x-(ev(x)@BB(q))
        def stp(x,q,sg):                                  # RK4 over one step from half index q, direction sg
            h=sg*dt; k1=v(q,x); k2=v(q+sg,x+h/2*k1); k3=v(q+sg,x+h/2*k2); k4=v(q+2*sg,x+h*k3); return x+h/6*(k1+2*k2+2*k3+k4)
        # x_i(t): smallest curve >= g rho_c that no ray crosses outward; periodic
        ext=4; N=(1+ext)*n; y=gr(0); 
        for lap in range(2):
            Y=[y]; new=[True]
            for j in range(n): r=stp(np.array([Y[-1]]),2*j,1)[0]; z=gr(j+1); Y.append(max(r,z)); new.append(z>r)
            y=Y[-1]
        o.xi=np.array(Y); new=np.array(new); new[0]=True
        # arrival events: j in [0,N], beyond 1.5 n every 4th
        J=[j for j in range(1,N+1) if new[(j-1)%n+1] and (j<=1.5*n or j%4==0)]
        # core at t0: extra nodes inside, arrival earlier; use a graded grid of n0 nodes at t0
        n0=int(os.environ.get('N0','0')) or max(100,int(n/3)); xin=o.xi[0]*(np.arange(1,n0+1)/n0)**2; X=np.full((n+1,n0+len(J)+1),np.nan)
        # rays with arrival J: integrate backward
        nr=len(J); cur=np.zeros(0); idx=[]; pos={j:k for k,j in enumerate(J)}; x=np.full(nr,np.nan)
        for j in range(N,0,-1):
            if j in pos: x[pos[j]]=o.xi[(j-1)%n+1] if j%n else o.xi[n]
            if j<=n: X[j,n0:n0+nr]=x
            a=~np.isnan(x); x[a]=stp(x[a],2*j,-1)
        X[0,n0:n0+nr]=x; X[0,:n0]=xin; X[:,-1]=1
        for j in range(n):                                # forward, rays below x_i(t_j)
            a=np.where(X[j]<=o.xi[j]*(1+1e-13))[0]; X[j+1,a]=stp(X[j,a],2*j,1); X[j+1,a[X[j+1,a]<=0]]=np.nan
        # numbers of rays: index of the ray on x_i(t_j)
        o.X=X; K=X.shape[1]; o.K=K; o.I=np.zeros(n+1,int); I=n0-1
        for j in range(n+1):
            if j>0 and new[j]: I=n0+pos[j]
            o.I[j]=I; assert abs(X[j,I]-o.xi[j])<1e-7*o.xi[j],(j,X[j,I],o.xi[j])
        o.lo=np.array([np.where(~np.isnan(X[j]))[0][0] for j in range(n+1)])       # first living ray
        F=o.F={q:np.full((n+1,K),np.nan) for q in 'th ka a B sg tau m kh mV tV kV_'.split()}; o.new=new; U=o.U; c0=None; o.xf=np.zeros(n+1)
        for j in range(n+1):
            a=np.arange(o.lo[j],K); x=X[j,a]; E=ev(x); q=2*j; thn,Gn,Bn=o.thn[q],o.Gn[q],o.Bn[q]; an=Gn/Bn-1; kn=(s.o.I@(Bn*thn*s.o.xi))/Bn; Vn=(Bn-0)*s.o.xi*(o.sgn[q]+an*thn); Vn[0]=(Vn[1]*s.x[2]-Vn[2]*s.x[1])/(s.x[2]-s.x[1])
            def der(u): t=u-s.o.A@u; m=(s.o.I@(2*thn*t*Bn))*s.o.xi/Bn; k=(s.o.I@(Bn*(t-(1+an)*kn*m)*s.o.xi))/Bn; return t,m,k
            u=U[j]*np.exp(-o.lam*j*dt); tu,mu,ku=der(u); tv,mv,kv=der(Vn)
            for nm_,w_ in dict(th=thn,ka=kn,a=an,B=Bn,sg=o.sgn[q],tau=tu,m=mu,kh=ku,tV=tv,mV=mv,kV_=kv).items(): F[nm_][j,a]=E@w_
            z=np.where(thn[1:]*thn[:-1]<0)[0]; z=z[s.x[z]>.02*o.rc[j]]
            o.xf[j]=0. if not len(z) else (lambda p:s.x[p]-thn[p]*(s.x[p+1]-s.x[p])/(thn[p+1]-thn[p]))(z[-1])
        F['V']=F['B']/X*(F['sg']+F['a']*F['th']); F['Tth']=F['sg']-F['th']+F['a']*F['th']-F['ka']; F['P2']=F['th']**2-F['ka']**2
        # label: c'=(1-a_C)c-int_{x_g}^1(1+a)(m[u]-c mV)dy/y - lam c (periodic solution)
        o.gam=gam                       # label rule: None: max(x_f,x_i); 0: x_f, or the center; gamma>0: x_f while it exists, otherwise min(1,gamma rho_c)
        o.xg=np.maximum(o.xf,o.xi) if gam is None else np.where(o.xf>0,o.xf,np.minimum(1.,gam*o.rc)); TH=float(os.environ.get('TH','0')); SM=float(os.environ.get('SM','0')); t1=abs(F['th'][:,-1]); o.xg=np.where((o.xf==0)&(t1<TH),1.,o.xg) if not SM else np.where(o.xf==0,o.xg**np.clip((t1-TH)/(SM-TH),0,1),o.xg)   # new: x_g=1 once |theta(t,1)|<TH and before the new zero of theta appears
        P,Q=np.zeros(n+1),np.zeros(n+1)
        for j in range(n+1): P[j]=1-F['a'][j,-1]-o.lam+o.upto1(j,F['mV'][j]); Q[j]=o.upto1(j,F['m'][j])
        cc=0.; e=[]
        for r in range(2):
            C=[cc]
            for j in range(n): cc=((1+P[j]*dt/2)*cc-dt/2*(Q[j]+Q[j+1]))/(1-P[j+1]*dt/2); C.append(cc)
            e.append((C[0],C[-1]))
        sl=(e[1][1]-e[0][1])/(e[1][0]-e[0][0]) if e[1][0]!=e[0][0] else 0.; of=e[0][1]-sl*e[0][0];
        # V changes sign with the background (sg0): u(t0+H)=sg0*sigma*|z| u, c(t0+H) V(t0+H)=c1*sg0*V(t0): label returns if c1*sg0=sg_u c0, sg_u= sign with u(H)=sg_u*|..|*u(0)
        uH=o.U[n]@o.U[0]/(o.U[0]@o.U[0]); su=np.sign(uH)*np.exp(-o.lam*o.H)*abs(uH); c0=of/(su*c.sg0-sl); C=[c0]; cc=c0
        for j in range(n): cc=((1+P[j]*dt/2)*cc-dt/2*(Q[j]+Q[j+1]))/(1-P[j+1]*dt/2); C.append(cc)
        o.cc=np.array(C); q=o.cc[:,None]; F['tau']-=q*F['tV']; F['m']-=q*F['mV']; F['kh']-=q*F['kV_']
        s0=np.sign(F['m'][0,-1]); [F.__setitem__(k,F[k]*s0) for k in ('tau','m','kh')]
        F['k']=np.full((n+1,K),np.nan)
        for j in range(n+1): a=np.arange(o.lo[j],K); x=X[j,a]; Cu=cum0((1+F['a'][j,a])*F['m'][j,a],x); F['k'][j,a]=np.interp(o.xg[j],np.r_[0,x],np.r_[0,Cu])-Cu
        o.ok=all((F['m'][j,o.I[j]:]>0).all() for j in range(n+1)); o.rho,o.chi,o.eta=F['tau']/F['m'],F['kh']/F['m'],F['k']/F['m']; o.t=T0+dt*np.arange(n+1)
    def prof(o,j,xs):
        """tau*, m* (label c(t_j)) at the points xs from the element representation, sign as F at t_0"""
        s=o.c.s; q=2*j; th,Gn,Bn=o.thn[q],o.Gn[q],o.Bn[q]; an=Gn/Bn-1; Vn=Bn*s.o.xi*(o.sgn[q]+an*th); Vn[0]=(Vn[1]*s.x[2]-Vn[2]*s.x[1])/(s.x[2]-s.x[1]); u=o.U[j]*np.exp(-o.lam*j*o.dt)-o.cc[j]*Vn; t=u-s.o.A@u; m=(s.o.I@(2*th*t*Bn))*s.o.xi/Bn; E=evm(s.o,xs); s0=np.sign(m[-1]) if j==0 else 1.; return E@t,E@m
    def upto1(o,j,m):
        a=np.arange(o.lo[j],o.K); x=o.X[j,a]; Cu=cum0((1+o.F['a'][j,a])*m[a],x); return Cu[-1]-np.interp(o.xg[j],np.r_[0,x],np.r_[0,Cu])
def cum0(f,x):
    """int_0^x f dy/y for f=O(y^2)"""
    return f[0]/2+cumt(f,np.log(x))
def cumt(f,l): return np.r_[0,np.cumsum(.5*(f[1:]+f[:-1])*np.diff(l))]
if __name__=='__main__':
    import time
    for a in sys.argv[1:]:
        nm,g,ref,st=(a.split(':')+['1','0'])[:4]; t=time.time(); o=G(nm,float(g),float(ref),int(st)); F=o.F; n=o.n; r=[]
        # checks: (2.1),(2.2) along rays by differences
        for j in range(n//10,n,n//10):
            k=np.arange(o.I[j],o.K-1); D_=lambda f:(f[j+1,k]-f[j-1,k])/(2*o.dt)+o.lam*f[j,k]; B=F['B'][j,k]/o.X[j,k]; f=lambda q:F[q][j,k]; e1=D_(F['tau'])-B*(f('a')*f('tau')-f('kh')+(1+f('a'))*f('th')*f('m')-f('Tth')*f('k')); e2=D_(F['m'])-B*((1+f('a'))*f('m')-2*f('ka')*f('kh')-f('P2')*f('k')); r.append((abs(e1).max()/abs(f('tau')).max(),abs(e2).max()/abs(f('m')).max()))
        print(a,'n',n,'rays',o.K,'core rays at t0,max',o.I[0]-o.lo[0]+1,max(o.I-o.lo)+1,'m>0:',o.ok,'residuals',' '.join('%.0e/%.0e'%v for v in r),'| c end/start %.4f'%(o.cc[-1]/o.cc[0]),'%.0fs'%(time.time()-t),flush=True)
        for j in range(0,n+1,n//12): a_=np.arange(o.I[j],o.K); m=lambda q:'%.3g..%.3g'%(np.nanmin(q[j,a_]),np.nanmax(q[j,a_])); print('   t %.2f x_i %.4f x_i/rc %.2f x_f %.3f | rho %s chi %s eta %s | crossing time of the core %.2f'%(o.t[j],o.xi[j],o.xi[j]/o.rc[j],o.xf[j],m(o.rho),m(o.chi),m(o.eta),0))
