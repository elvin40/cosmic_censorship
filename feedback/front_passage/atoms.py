"""Rays that are still at x>0 after one half period (period for drift): x_*(t0) = largest start point that reaches the center; amplification A of a jump of delta theta along them (dA/dt=(aB/x)A), against the factor of the leading multiplier.
Then the image of psi0+eps*(smoothed step of width w at y0): S/x of the image at the ray, for w -> 0. usage: names shift"""
from state import *
def step(x1,x2,Lm):
    def f(X): t=np.clip((X-x1)/(x2-x1),0,1); return Lm*t*t*(3-2*t),0
    return f
lam=step(-1.,1.5,12.)
def ray(c,i,x,n=None):                       # returns path x(t) (nan after the center), log amplification
    s=c.s; dt=c.H/c.n; X=[x]; A=0.; e=s.o.ev
    def f(j,frac,x): r=e(np.array([x]))[0]; j=j%c.n; B=(1-frac)*(r@s.B[j])+frac*(r@s.B[j+1]); G=(1-frac)*(r@s.G[j])+frac*(r@s.G[j+1]); return x-B,(G-B)/x
    for j in range(i,i+(n or c.n)):
        k1,a1=f(j,0,x); xm=x+dt/2*k1
        if xm<=.002*c.rc.min(): return np.array(X),-np.inf
        k2,a2=f(j,.5,xm); x=x+dt*k2; A+=dt*a2
        if x<=.002*c.rc.min(): return np.array(X),-np.inf
        X.append(x)
    return np.array(X),A
def xstar(c,i):
    lo,hi=0.,1.
    for _ in range(30):
        q=(lo+hi)/2; lo,hi=(q,hi) if ray(c,i,q)[1]==-np.inf else (lo,q)
    return hi
if __name__=='__main__':
    for nm in sys.argv[1].split(','):
        c=get(nm); s=c.s; i=c.ph(float(sys.argv[2])); xs=xstar(c,i); Q=c.map(i); print(nm,'x_* = %.4f, log(1/x_*) = %.3f, H(1-kap) = %.3f'%(xs,-np.log(xs),c.H*(1-s.kap)))
        y0=xs+.6*(1-xs); X,A=ray(c,i,y0); x1=X[-1]; print('   ray from %.4f ends at %.4f; jump factor e^%.2f, leading multiplier e^%.2f, ratio %.2e'%(y0,x1,A,np.log(abs(c.w[0])),np.exp(A)/abs(c.w[0])))
        c.setN(i); N=c.Nop; m=c.J@N; e0=np.sign(s.th[i][-1]); lx=lam(np.log(np.maximum(s.x,1e-9)/c.rc[i]))[0]; S=e0*2*(s.th[i]*s.x)[:,None]*s.o.D+lx[:,None]*N; Z=s.x/c.rc[i]; po=np.linalg.pinv(np.vstack([N,s.mean]),rcond=1e-10)[:,:s.nx]
        psi=po@(Z**2/(1+Z**2)); mx=(m@psi)[-1]; ev=s.o.ev(np.linspace(max(x1-.12,.02),min(x1+.12,1),1201)); ev0=s.o.ev(np.geomspace(.3*c.rc[i],1,2500))
        for w in (.08,.04,.02,.01,.005):
            tau=.05*mx*.5*(1+np.tanh((s.x-y0)/w)); g=e0*(tau+s.o.I@(tau*s.o.xi)); g-=g[0]; u=psi+g                # psi with delta theta = tau
            a=ev0@(S@u); Nm=(ev0@(N@u)/(ev0@(m@u)))[np.geomspace(.3*c.rc[i],1,2500)>2.1*c.rc[i]]; b=ev@(S@Q@u); print('   w %.3f | start: min S/m_C %.4f, max N/m (x>x1) %.3f | image: min S/m_C near the ray %.3f'%(w,a.min()/mx,Nm.max(),b.min()/(m@Q@u)[-1]),flush=True)
