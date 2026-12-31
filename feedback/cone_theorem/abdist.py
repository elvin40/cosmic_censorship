"""Distance of the stored A and B backgrounds in the norm X: |log(H_A/H_B)|, sup over (t/H,x) of |d_x(h_A-h_B)|, after alignment of the phase at t0; also sup|h_x|, sup|h_xx| of B."""
from base import *
for s in sys.argv[1:]:
    A,B=bgrd(s+'A',.5),bgrd(s+'B',.5); ia,ib=A.ph(T0)/A.n,B.ph(T0)/B.n; sig=np.arange(200)/200; x=np.r_[np.geomspace(1e-3,1,300)]
    def hx(c,s0):
        z=s0+sig; w=np.floor(z); h=np.vstack([c.at(np.array([v-q])) for v,q in zip(z,w)]); d=h@c.s.o.D.T; E=evm(c.s.o,x); return (d@E.T)*np.where(w>0,c.sg0,1.)[:,None],((d@c.s.o.D.T)@E.T)
    def dist(off): return abs(ha*sg-hx(B,ib+off)[0])
    ha,_=hx(A,ia); hb,hbb=hx(B,ib); sg=1. if abs(ha-hb).max()<abs(ha+hb).max() else -1.
    from scipy.optimize import minimize_scalar; r=minimize_scalar(lambda e:dist(e).max(),bounds=(-.006,.006),method='bounded',options=dict(xatol=1e-7))
    rc=np.interp((ib/1+sig)%1,np.arange(B.n+1)/B.n,B.rc)[:,None]; W=x+rc; print('%-4s |log(H_A/H_B)| %.1e | sup|d_x(h_A-h_B)| %.2e (phase offset %.1e) | weighted by x+rho_c: %.2e, and sup of (x+rho_c)|h_x| %.2f, (x+rho_c)^2|h_xx| %.1f | sup|h_x| %.1f, sup|h_xx| %.1e'%(s,abs(np.log(A.H/B.H)),r.fun,r.x,(W*dist(r.x)).max(),(W*abs(hb)).max(),(W**2*abs(hbb)).max(),abs(hb).max(),abs(hbb).max()),flush=True)
