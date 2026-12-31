"""Where the interior equation enters the linearized mass law. For every loop h(t,x), e:=h_t-F(h). Exactly:
 m_t = (B-x)m_x+(B/x){(1+a)m-2 kap khat+(theta^2-kap^2)b} + X,  X=d^2M[psi,e]=Pi-<Pi>_x-Cov_x(Gam[psi],Gam[e]), Pi=2 int tau[psi]tau[e]ds/s, <.>_x mean over (0,x) with density g.
At C with b(1)=0: q'=(1+a)q-2 zeta dzeta+X_C. Test on the leading mode (label of C) of the loops; size of X relative to the other terms. usage: defect.py"""
from loops_c import *
p3=np.load(D+'/../domination/data/loop3.npz')['p']
def run(g,h,nm):
    J,Jc,V,b1,a,B,th=ops(g,h); o=g.o; n=g.n; dt=H/n; I=np.eye(o.nx); W=np.linalg.solve(I-dt/2*J,I+dt/2*J); M=I
    for w in W: M=w@M
    r,U=np.linalg.eig(M[1:,1:]-M[:1,1:]); i=np.argsort(-abs(r)); i=[j for j in i if abs(r[j].imag)<1e-9][0]; lam=np.log(abs(r[i]))/H; u=np.r_[0,U[:,i].real]; A,xi,x=o.A,o.xi,o.x; F=o.rhs(h); e=g.dt(h,-1)-F; G=B*(1+a)
    Us=[u]
    for w in W: Us.append(w@Us[-1])
    Us=np.array(Us)*np.exp(-lam*dt*np.arange(n+1))[:,None]; out=[]
    def mass(k,v): t=v-A@v; Ga=o.I@(2*th[k]*t*xi); return Ga-(A@(G[k]*Ga))/B[k],t,Ga
    ms=[]
    for k in range(n):                       # background at midpoints, mode at midpoints by averages of the ends
        v=.5*(Us[k]+Us[k+1]); m,t,Ga=mass(k,v); te=e[k]-A@e[k]; Ge=o.I@(2*th[k]*te*xi); Pi=o.I@(2*t*te*xi); E=lambda f:(A@(G[k]*f))/B[k]; X=Pi-E(Pi)-(E(Ga*Ge)-E(Ga)*E(Ge)); kp=(o.I@(B[k]*th[k]*xi))/B[k]; kh=(o.I@(B[k]*(t-(1+a[k])*kp*m)*xi))/B[k]
        ms.append((m[-1],(1+a[k,-1])*m[-1],-2*kp[-1]*kh[-1],X[-1]))
    q,T1,T2,X=np.array(ms).T; s=-np.sign(r[i].real); qe=np.r_[s*q[-2:],q,s*q[:2]]; dq=(-qe[4:]+8*qe[3:-1]-8*qe[1:-3]+qe[:-4])/(12*dt)+lam*q; rel=lambda f:np.sqrt((f**2).mean())/np.sqrt((T1**2).mean())
    print('%-10s nx %d n %d rate of the real mode %.3f | rms relative to (1+a)q: law without X %.2e, with X %.2e, size of X %.2f, of 2 zeta dzeta %.2f'%(nm,o.nx,n,lam,rel(dq-T1-T2),rel(dq-T1-T2-X),rel(X),rel(T2)),flush=True)
if __name__=='__main__':
    for g in (Grid(3,16,200),Grid(4,18,400)):
        for s in (1.,.8,.5): run(g,s*g.h0,'%.1f*sol1'%s)
        run(g,g.h0+g.basis(p3,28,12),'loop3')
