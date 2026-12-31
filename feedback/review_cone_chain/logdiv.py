"""Is delta chi at x_i bounded on the cone K' of CORE_RESPONSE (core bound constant in x)?  chi=kh/m contains int_0^x tau dy/y.
Data: core dtau=beta w0 m_i on x>eps (linear to 0 below), corrected to dm_i=0 on the outer half of the core. Reports dchi_i/w0 at t0 and at later times."""
from flow import *
nm,n=sys.argv[1],int(sys.argv[2]); b=Bg(nm,n); c=Cone(b,900); eps=[1e-2,1e-3,1e-4,1e-5,1e-6,1e-7]
X=np.unique(np.r_[c.X,np.geomspace(1e-9,c.x0,1200)]); i=int(np.where(X==c.x0)[0][0]); o=b.at(0); F=fields(o,X,(c.s*(c.u(X)-c.c*c.V(X)))[:,None]); base=F; mi=F[5][i,0]; th,a,B=(F[k][:,0] for k in (0,1,2)); ker=cum_row(X[:i+1],2*(th*B)[:i+1]); D_=np.zeros((len(X),len(eps)))
for k,e in enumerate(eps):
    r=np.where(X>e,1.,X/e)*(X<=c.x0); # subtract on [x*,x_i] a constant -1 so that dm_i=0: choose x* by bisection
    lo,hi=0.,c.x0
    for _ in range(60):
        s=(lo+hi)/2; q=np.where(X[:i+1]>s,-1.,r[:i+1]); lo,hi=(s,hi) if ker@q<0 else (lo,s)
    r[:i+1]=np.where(X[:i+1]>hi,-1.,r[:i+1]); D_[:,k]=BETA*mi*r
P=psi_of(X,D_); xi=c.xi; ref=c.s*(c.u(X)-c.c*c.V(X))[:,None]; out=[]
def cb(j,x,Q):
    if j in (0,1,2,4,8,16,32,64,128,256):
        i,Xg,Pg=grid(x,Q); F=fields(b.at(2*j),Xg,Pg); I=lambda f:np.array([np.interp(xi[j],Xg,f[:,k]) for k in range(f.shape[1])]); m=I(F[5]); kh=I(F[6]); d=(kh[:-1]-kh[-1]*m[:-1]/m[-1])/m[-1]; out.append((j*b.dt,d))
print('columns: eps =',eps)
evolve(b,X,np.c_[P,ref],cb)
for t,d in out: print('t-t0 %.4f  dchi_i/w0:'%t,' '.join('%9.4f'%v for v in d))
print('increment per decade at t0: expected beta*log(10)=%.4f (times B(0)/B(x_i)=%.3f)'%(BETA*np.log(10),float(o['B'](0.)/o['B'](c.x0))))
