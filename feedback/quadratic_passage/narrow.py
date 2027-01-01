"""Narrow perturbations. A peak of p of width eta->0 is carried along the ingoing ray dx/dt=-(B-x); N-norm factor^2 = (w_out/w_in) exp int(3aB/x-1)dt (exact limit eta->0).
Rest: factor relative to |v|, times tan of the exit cone: must be < q of two.py (else q is replaced by it). Passage: factor against |P|.  Then an attack: the exit-cone element u+peak of the largest admitted size, evolved numerically over one half period on the finer grid, cos^2 with h_x at the end.
usage: narrow.py names"""
from quad import *
G0=.4; te,tx=-1.,.75; qx,qe=(2.,-2.,1.),(2.,-4.,1.)
def ray(b,y,t0,t1,n=400):
    x=np.array(y); I=np.zeros_like(x); dt=(t1-t0)/n; iv=lambda c,x:np.interp(x,b.x,c)
    for i in range(n):
        f=b.f((t0+(i+.5)*dt)/b.H); d=lambda x:-(iv(f['B'],x)-x); xm=x+dt/2*d(x); x=np.clip(x+dt*d(xm),0,1); r=np.maximum(xm,1e-9); I+=dt*(3*iv(f['a'],xm)*iv(np.r_[f['B'][1]/b.x[1],f['B'][1:]/b.x[1:]],xm)-1)
    return x,I
for nm in sys.argv[1:]:
    R=Run(nm,48); b=R.b; tf=R.tf; fx,fe=b.f((tf+tx)/b.H),b.f((tf+te)/b.H); Fx=Fr(R,0,qx,f=fx); Fe=Fr(R,0,qe,f=fe); lw=lambda q,f,x:np.interp(np.log(np.maximum(x,1e-12)),np.log(b.x[1:-1]),np.log(wt(b,f,q))[1:-1])
    P=np.eye(b.N); n=b.n; st=lambda t0,t1,P:P
    def step(t0,t1):
        n=int(round((t1-t0)/b.dt)); dt=(t1-t0)/n; P=np.eye(b.N)
        for i in range(n): t=t0+(i+.5)*dt; A1,A2=(b.Lp(b.f((t+c*dt)/b.H)) for c in (-g3,g3)); P=expm(dt/2*(A1+A2)+np.sqrt(3)/12*dt**2*(A2@A1-A1@A2))@P
        return P
    L,P=step(tf+tx-b.H,tf+te),step(tf+te,tf+tx); z=fx['hx']/Fx.nh; nv=np.linalg.norm(Fe.pr(Fe.r*(L@z))); y=np.exp(np.linspace(np.log(.02*fx['rc']),np.log(.98),40)); x1,I1=ray(b,y,tf+tx-b.H,tf+te); x2,I2=ray(b,np.maximum(x1,1e-9),tf+te,tf+tx); fl=.5*(I1+lw(qe,fe,x1)-lw(qx,fx,y)); y2=np.exp(np.linspace(np.log(.02*fe['rc']),np.log(.98),40)); x3,I3=ray(b,y2,tf+te,tf+tx); fp=.5*(I3+lw(qx,fx,x3)-lw(qe,fe,y2)); t=np.sqrt(1/G0-1)
    worst=1.; T=P@L; u=Fx.pr(Fx.r*z); u/=np.linalg.norm(u)
    for y0 in np.exp(np.linspace(np.log(.1*fx['rc']),np.log(.95),30)):
        for eta in (.3,.1,.03):
            for sg in (1,-1): pk=np.exp(-(np.log(np.maximum(b.x,1e-12)/y0)/eta)**2); k=Fx.pr(Fx.r*pk); k=k-(k@u)*u; c=sg*t/np.linalg.norm(k); p=z*(1-c*0)+c*(pk-(Fx.pr(Fx.r*pk)@u)*z); o=Fx.pr(Fx.r*(T@p)); worst=min(worst,(o@u)**2/(o@o)*np.sign(1))
    print('%s: carried peak, rest: largest factor*tan/|v| = %.1e; passage: largest log factor %.2f | attack with %d peaks of the largest admitted size: smallest cos^2 at the end %.3f (needed > %.2f)'%(nm,t*np.exp(fl.max())/nv,fp.max(),180,worst,G0),flush=True)
