"""Scaled window tau_e=-.35H, tau_x=.13H for solution 1 and for loops with the same half period. NOQ=1: no quotient by V_x (for a loop V_x is not an exact solution). Prints the defect of V_x under the half-period map. usage: controls.py names"""
import join; from join import *
NQ=bool(os.environ.get('NOQ'))
if NQ:
    class F0(Fw):
        def __init__(s,b,f,w): s.f=f; s.w=w; s.r=np.sqrt(b.Q*w); s.e=np.zeros(b.N); u=s.r*f['hx']; s.nh=np.linalg.norm(u); s.u=u/s.nh
    join.Fw=F0
m=40
for nm in sys.argv[1:]:
    H=Bg(nm).H; join.TX=.13*H; T=join.setup(nm,-.35*H,m); R,b,P,L,fe,fx,Fx,B,us,qx,Tx=T
    a=L@fx['Vx']; r=np.sqrt(b.Q*wt(b,fe,(2.,-2.,1.))); d=np.linalg.norm(r*a-(r*a)@(r*fe['Vx'])/np.linalg.norm(r*fe['Vx'])**2*(r*fe['Vx']))/np.linalg.norm(r*a); ev=np.linalg.eigvals(P@L); ev=ev[np.argsort(-abs(ev))][:4]
    if NQ: Fx=F0(b,fx,wt(b,fx,(2.,-2.,1.))); qx,Tx=data(R,Fx,m); T=(R,b,P,L,fe,fx,Fx,P.T@(Fx.r*Fx.u),us,qx,Tx)
    for k in ('p4','p6'):
        w=weight_e(b,fe,k,T[7],us); o=chain(T,w,['R','b','h'],m); print('%s H %.2f quotient %s defect of V_x over the rest %.3f rates %s | w %s cos2(v,b) %.3f | '%(nm,H,not NQ,d,np.round(np.log(ev.astype(complex))/H,2),k,o['cos2(v,b)'])+' | '.join('%s: %.3f<%.3f out %.3f'%((a,)+o[a][:3]) for a in 'Rbh'),flush=True)
