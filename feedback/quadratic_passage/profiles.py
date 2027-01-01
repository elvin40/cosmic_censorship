"""Chain of two inclusions between cones with prescribed axes (not taken from the spectral data of the map). Exit weight w_x, entry weight w_e of pineq.py.
Exit axes: h_x; (1+X)^-2. Entry axes: h_x; R = plateau solution of Theorem 2 as p, x^-2 y, y=z^(-nu/2)J_nu, Z=2.08H (log x -> log x-1), times X^2/(1+X^2); R*theta (sign change at the front).
With EXPL=1 the entry weight is x^3 L/R. Printed: threshold sin^2(u_e,P^T u_x), ceiling cos^2(u_e,L u_x); chain: gamma_x=0.4 -> largest gamma_e by the rest -> largest gamma_x by the passage. usage: profiles.py tau_e names"""
import sys; argv=sys.argv; sys.argv=['two.py',argv[1],'.75','-2:-90','50']; from two import *; from limitgap import zeros,jve_log
te=float(argv[1]); qe=(2.,-2.,1.,10.); EXPL=os.environ.get('EXPL'); ETA=float(os.environ.get('ETA',1.)); PW=float(os.environ.get('PW',1.))
import quad
class Fw(Fr):
    def __init__(s,b,f,w): s.f=f; s.w=w; s.r=np.sqrt(b.Q*w); e=s.r*f['Vx']; s.e=e/np.linalg.norm(e); u=s.pr(s.r*f['hx']); s.nh=np.linalg.norm(u); s.u=u/s.nh
for nm in argv[2:]:
    R=Run(nm,48); b=R.b; tf=R.tf; P=step(b,tf+te,tf+.75); L=step(b,tf+.75-b.H,tf+te); fe,fx=b.f((tf+te)/b.H),b.f((tf+.75)/b.H); Fe,Fx=Fr(R,0,qe,f=fe),Fr(R,0,(2.,-2.,1.),f=fx); x=b.x; Xe,Xx=x/fe['rc'],x/fx['rc']; Z=2.08*b.H; mu=zeros(Z)[0]; Lc=-np.log(fe['rc']); xx=np.maximum(x,1e-12); q=np.clip((ETA-np.log(xx))/(Lc+ETA),1e-12,1.); z=Z*np.sqrt(q); y=-(mu+1)*np.log(z)+jve_log(mu+1,np.minimum(z,Z*.999999)); pr=np.exp(y-y.max())/xx**2*fe['rc']**2*Xe**2/(1+Xe**2)
    if EXPL:      # entry weight x^3 L/R of Theorem 2 (log x -> log x-ETA), to the power PW, times (1-x) and the core factor
        z1=np.minimum(z,Z-1.5); lw=3*np.log(xx)+(2*mu+1)*np.log(z1)+jve_log(mu,z1)-jve_log(mu+1,z1); w0=np.zeros(b.N); lw=PW*lw+np.where(xx>0,-.5*np.log(Xe**2/(1+Xe**2)+1e-300),0)+np.log(np.maximum(1-x,1e-300)); w0[1:]=np.exp(lw[1:]-lw[1:].max()); w0[-1]=0; Fe=Fw(b,fe,w0)
    un=lambda F,c:(lambda v:v/np.linalg.norm(v))(F.pr(F.r*c)); EX=dict(h=un(Fx,fx['hx']),f=un(Fx,(1+Xx)**-2.)); EN=dict(h=un(Fe,fe['hx']),R=un(Fe,pr),Rth=un(Fe,pr*fe['th'])); m=50; qe_,Te=data(R,Fe,m); qx_,Tx=data(R,Fx,m); Pm=Fx.pr(Fx.r[:,None]*(P@Te)); Lm=Fe.pr(Fe.r[:,None]*(L@Tx)); o=[]
    for kx,ux in EX.items():
        bk=Pm.T@ux; bk/=np.linalg.norm(bk); v=Lm@(qx_.T@ux); v/=np.linalg.norm(v); sP,UP=np.linalg.eigh(Pm.T@Pm); sL,UL=np.linalg.eigh(Lm.T@Lm); sP,sL=np.maximum(sP,1e-300),np.maximum(sL,1e-300)
        for ke,ue in EN.items():
            c=qe_.T@ue; y1=nxt(sL,UL.T@(Lm.T@ue),UL.T@(qx_.T@ux),.4)[0]; y2=nxt(sP,UP.T@(Pm.T@ux),UP.T@c,np.exp(y1))[0] if y1>-12 else -99; o.append('%s>%s: %.3f<%.3f, .4>%.3f>%.3f'%(kx,ke,1-(c@bk)**2,(ue@v)**2,np.exp(y1),np.exp(y2)))
    print(nm,'H %.2f tau_e %.2f |'%(b.H,te),' | '.join(o),flush=True)
