"""Hypotheses (A), (B) of the uniform theorem in numbers. Exit cone: weight (2,-2,1), (1-x), axis h_x, gamma=G0 (default 1/4). L=rest, P=passage. v=L u_x.
(A) Lp=l(p)(v+r) on the exit cone, |r|<=q|v|, l>=growth. (B) angle(u_x,Pv)+asin(q |P||v|/|Pv|)<arccos sqrt(gamma_x). Entry norm: weight (2,a1,1),(1-x). Entry value -100+X0 means the weight (2,-2,1) times 1/(1+X^2)+1/X0^2 (same decay as at the exit for large X). Both times are hit exactly (fresh propagators). usage: two.py tau_e tau_x "a1x:a1e,..." m names"""
from quad import *
te,tx=float(sys.argv[1]),float(sys.argv[2]); G0=float(os.environ.get('G0',.25)); PA=[tuple(map(float,c.split(':'))) for c in sys.argv[3].split(',')]; m=int(sys.argv[4])
def step(b,t0,t1):
    n=max(1,int(round((t1-t0)/b.dt))); dt=(t1-t0)/n; P=np.eye(b.N)
    for i in range(n): t=t0+(i+.5)*dt; A1,A2=(b.Lp(b.f((t+c*dt)/b.H)) for c in (-g3,g3)); P=expm(dt/2*(A1+A2)+np.sqrt(3)/12*dt**2*(A2@A1-A1@A2))@P
    return P
for nm in sys.argv[5:]:
    R=Run(nm,48); b=R.b; tf=R.tf; Sp=step(b,tf+te,tf+tx); Sl=step(b,tf+tx-b.H,tf+te); f=b.f((tf+te)/b.H); f1=b.f((tf+tx)/b.H); lam=np.log(np.sort(abs(np.linalg.eigvals(Sp@Sl)))[::-1][:2])/b.H
    for ax,a1 in PA:
        Fx=Fr(R,0,(2.,ax,1.),f=f1); qx,Tx=data(R,Fx,m)
        Fe=Fr(R,0,(2.,a1,1.) if a1>-80 else (2.,-2.,1.,a1+100),f=f); qe,Te=data(R,Fe,m); Pm=Fx.pr(Fx.r[:,None]*(Sp@Te)); Lm=Fe.pr(Fe.r[:,None]*(Sl@Tx)); u=qx.T@Fx.u; u/=np.linalg.norm(u); v=Lm@u; nv=np.linalg.norm(v); e=v/nv; l=Lm.T@e/nv; lp=l-(l@u)*u; W=Lm-np.outer(e,e@Lm); W=W-np.outer(W@u,u); t=np.sqrt(1/G0-1); low=1-t*np.linalg.norm(lp); q=t*np.linalg.norm(W,2)/nv/max(low,1e-9)
        Pv=Pm@(qe.T@e); npv=np.linalg.norm(Pv); nP=np.linalg.norm(Pm,2); ang=np.degrees(np.arccos(min(1,abs(Fx.u@Pv)/npv))); k=nP/npv; add=np.degrees(np.arcsin(min(1.,q*k))); c0=np.cos(np.radians(ang))*npv-nP*q; gr=np.log(nv*low*max(c0,1e-300))/R.H     # <u_x,Tp> >= nv low (cos(ang)|Pe|-|P|q) <u_x,p>
        print('%s H %.2f entry %.2f a1 exit %.0f entry %.0f: q %.2e, |P||v|/|Pv| %.2f, product %.3f | angle(h_x,Pv) %.1f + %.1f deg < limit: %s (cos^2 of the sum %.3f) | min l on the cone %.3f | rate>= %.2f (lambda %.2f, %.2f)'%(nm,R.H,te,ax,a1,q,k,q*k,ang,add,ang+add<np.degrees(np.arccos(np.sqrt(G0))),np.cos(np.radians(ang+add))**2,low,gr,*lam),flush=True)
