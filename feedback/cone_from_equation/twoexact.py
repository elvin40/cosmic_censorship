"""Comparison with two exact solutions (fixed central time u, fixed r): e1=V/B(t,0) (times e^t; change of the singular time, rate 1), e2=x h_x-rho_c V/B(t,0) (scaling, rate 0).
(0) check on solution 1: residual of both in the equation with the label of the center.
(1) w=|Q e1|/max+|Q e2|/max for Q=tau and Q=d_x: common zeros?  (2) leading mode in this label: psi^u=psi+beta V, r(t)=sup |Q psi^u|/(|Q e1|+|Q e2|): log growth minus 1 (rate of e1) by phase of the passage.
usage: twoexact.py names | check"""
import sys; from exact import *
def sgn_end(c,s,md,g,beta,n):
    f=lambda i:(lambda h:md['d'][i]*g[i]+beta[i]*(s.o.rhs(h[None])[0]+s.x*(s.o.D@h)))(s.hs[i])
    a,b=f(0),f(n); a=a-a[0]; b=b-b[0]; k=(a@b)/(a@a); return np.array([abs(b-k*a).max()/abs(b).max(),abs(k)/g[n]])
import warnings; warnings.filterwarnings('ignore')
if sys.argv[1]=='check':
    from loops_c import *
    for g in (Grid(3,16,200),Grid(4,18,400)):
        h=g.h0; J,Jc,V,b1,a,B,th=ops(g,h); o=g.o; B0=B[:,0]; n=g.n; t=g.tm*H
        # rho_c = e^t int_t^inf B(s,0)e^{-s}ds: solves rho'=rho-B0, H-periodic: spectral
        rho=np.linalg.solve(np.eye(n)-g.dt(np.eye(n),1),B0); e1=V/B0[:,None]; e2=o.x*(h@o.D.T)-rho[:,None]*e1
        for nm,e,lam in (('e1',e1,1.),('e2',e2,0.)):
            R=g.dt(e,-1)+lam*e-np.einsum('tij,tj->ti',Jc,e); R=R-R[:,:1]; print('solution 1 nx %d n %d %s relative residual at fixed (u,r) %.1e; periodic up to sign'%(o.nx,n,nm,abs(R).max()/abs(e).max()))
    sys.exit()
for nm in sys.argv[1:]:
    c=state.get(nm); s=c.s; x=s.x; n=c.n; md=np.load(D+'/../domination/data/%s.npz'%nm); st=max(1,n//200); ii=np.unique(np.r_[np.arange(0,n+1,st),n]); H=c.H; dt=H/n; lam=np.log(abs(float(md['mu'])))/H; g=md['g']; Th=np.eye(s.nx)-s.o.A
    q=[]; Vn=[]; B0=s.B[:,0]; sgp=c.sg0*np.sign(float(md['mu']))
    # beta: psi^u=psi+beta V with psi=g d; beta(t)=int_{-inf}^t (u_s/u_t) M(1)ds, u_t ~ e^{-t}B0
    M1=np.zeros(n+1)
    for i in range(n+1):
        k=i%n; f=c.sg0 if i==n else 1.; d=md['d'][i]*g[i]; hsg=f
        Ga=s.o.I@((2*s.th[i]*s.o.xi)*(d-s.o.A@d)); m=Ga-(s.o.A@(s.G[i]*Ga))/s.B[i]; M1[i]=s.o.I[-1]@((s.G[i]/s.B[i])*m*s.o.xi)
    w=np.exp(-s.ts)*B0*M1; I=np.r_[0,np.cumsum(.5*(w[1:]+w[:-1])*dt)]; mu=float(md['mu'])*c.sg0        # beta V transforms like psi: M1(t+H)=mu*sg0*M1(t)
    past=I[-1]/(mu*np.exp(-H)-1); beta=(past+I)*np.exp(s.ts)/B0
    out=[];mins=[]
    for i in ii:
        h=s.hs[i]; hx=s.o.D@h; V=s.o.rhs(h[None])[0]+x*hx; e1=V/B0[i]; e2=x*hx-c.rc[i]*e1; p=(md['d'][i]*g[i]+beta[i]*V); row=[]
        for Q in (Th,s.o.D):
            a1,a2,pp=abs(Q@e1),abs(Q@e2),abs(Q@p); u=(a1/a1.max()+a2/a2.max())[1:]/(np.minimum(1,x[1:]/c.rc[i]) if Q is Th else 1.); jm=u.argmin(); mins.append((u[jm],x[1:][jm]/c.rc[i])); row.append(np.log((pp[1:]/(a1+a2)[1:]).max()))
        out.append(row)
    out=np.array(out); res=np.abs(sgn_end(c,s,md,g,beta,n))
    mins=np.array(mins).reshape(-1,2,2); t=s.ts[ii]
    zf=np.array([(lambda th:(x[np.where(th[1:]*th[:-1]<0)[0][-1]] if (th[1:]*th[:-1]<0).any() else 0.))(np.where(x>.02*c.rc[i],s.th[i],np.nan_to_num(s.th[i][x>.02*c.rc[i]][0]))) for i in ii])
    ph=np.where(zf==0,0,np.where(zf>2.5*c.rc[ii],1,2)); L=[]
    for j in range(2):
        r=out[:,j]-t*1.; dr=np.diff(r); L.append(' '.join('%s %+.2f (time %.2f)'%(nmz,dr[ph[:-1]==k].sum(),(ph[:-1]==k).sum()*dt*st) for k,nmz in ((0,'no zero'),(1,'zero outside core'),(2,'zero in core')))+' total %+.2f'%(r[-1]-r[0]))
    print('return of the mode in this label: defect %.1e, factor/|mu| %.6f |'%tuple(res),'%-5s H %.3f (lam-1)H %.3f | tau: min w %.1e at x/rho_c %.2f; log growth of the ratio: %s | d_x: min w %.1e at x/rho_c %.2f; %s'%(nm,H,(lam-1)*H,mins[:,0,0].min(),mins[mins[:,0,0].argmin(),0,1],L[0],mins[:,1,0].min(),mins[mins[:,1,0].argmin(),1,1],L[1]),flush=True)
