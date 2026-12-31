"""Background hypotheses (B1') kappa<1 and every ray leaves, (B2) theta != 0 at t0, h_x(t0,0) != 0; constants of Lemma 4 (explicit bound of ||K_0||)."""
from resp import *
def run(nm,ref=.5):
    o=G(nm,3.,ref,0,gam=6.); c=o.c; s=c.s; F=o.F; n=o.n; H=o.H; dt=o.dt; th=o.thn[0]; X=s.x
    thx=abs(th[1:]/X[1:]); hx0=abs(o.sgn[0][1]/X[1]); sg=np.unique(np.sign(th[1:]))
    # ray map over one H, from t0
    ev=lambda x:evm(s.o,np.clip(x,0,1)); BB=lambda q:o.Bn[q%(2*n)]; x0=np.r_[np.linspace(.001,.99,300),1-np.geomspace(1e-2,1e-6,60)]; x=x0.copy(); v=lambda q,x:x-ev(x)@BB(q)
    for j in range(n): h=dt; k1=v(2*j,x); k2=v(2*j+1,x+h/2*k1); k3=v(2*j+1,x+h/2*k2); k4=v(2*j+2,x+h*k3); x=np.where(x<=0,0,x+h/6*(k1+2*k2+2*k3+k4))
    x=np.maximum(x,0); worst=((1-x)/(1-x0)).min(); kap=1-np.log(((1-x)/(1-x0))[-1])/H
    # alpha(t) of Lemma 4: bound of |right side| by alpha(t) sup|Xi|, with the actual background functions at each t (sums, no analytic simplification)
    al=np.zeros(n+1); c1=np.zeros(n+1)
    for j in range(n+1):
        k=np.arange(o.lo[j],o.I[j]+1); f=lambda q:F[q][j,k]; y=o.X[j,k]; a,B,t_,ka,P2=f('a'),f('B'),f('th'),f('ka'),f('P2'); w=np.diff(np.r_[0,y]); I0=lambda u:np.cumsum(.5*(u+np.r_[0,u[:-1]])*w); L0=lambda u:cum0(u,y)
        M=2*I0(2*abs(t_)*B)/(y*B); kb=L0((1+a)*M); c1_=(2*B[-1]+L0(B*(1+a)*abs(ka)*M)[-1])/B[-1]; ts=F['tau'][j,k]; ps=ts+cum0(ts,y); Ps=np.ptp(np.r_[0,ps])/F['m'][j,k[-1]]; gp=B[-1]/y[-1]*(2*abs(ka[-1])*c1_+abs(P2[-1])*kb[-1]); c1[j]=c1_
        al[j]=max((2*a*B/y+abs(f('V'))*kb[-1]+B/y*abs(t_)*(1+a)*M).max(),B[-1]/y[-1]*(c1_+(abs(t_[-1])+abs(ka[-1]))*kb[-1]))+gp*Ps
    mi=F['m'][np.arange(n+1),o.I]; bmin=o.Bn[:,0].min(); cZ=1+max(0,np.log(2*o.xi[0]/bmin)); print('%-5s sigma_b %+d kappa %.4f (time mean of a_C %.4f) | min over starts x of (1-X(H))/(1-x) %.4f (needed > 1; near C e^{(1-kappa)H}=%.2f, measured %.2f) | t0: theta one sign %s, min |theta|/x %.3f, |h_x(0)| %.3f | min B(t,0) %.3f, min x_i %.3f, max x_i %.3f | sup c1 %.2f, cZ %.2f, int alpha dt %.0f, transit time delta0=min x_i/2'%(nm,c.sg0,kap,1-(1-s.kap),worst,np.exp((1-s.kap)*H),((1-x)/(1-x0))[-1],len(sg)==1,thx.min(),hx0,bmin,o.xi.min(),o.xi.max(),c1.max(),cZ,np.trapezoid(al,dx=dt)),flush=True)
for nm in sys.argv[1:]: run(nm)
