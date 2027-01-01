"""Linear response of the central blueshift K_c(y) at a FIXED ray label y<V for the leading mode (label of C fixed), at all phases of the period.
x=r/r_C, t=-log r_C. Rays: dx/dt = x-B, B=gbar/gbar_C. A ray at the center at time t is traced back until 1-x < tol; there 1-x = eta*exp(b(s)), b=int(1-a_C), eta=V-y.
So log eta(t) and D(t) = delta log eta at fixed t follow. e = -(log eta)' > 0. K_c = t + log gbar_C + log eta + log e + const.
delta K at fixed t: dlog gbar_C + D - D'/e ; at fixed label: add K' D/e (method 1, needs time derivatives).
Method 2, no time derivative: K_c = int F dt along the ray, F=a*B/x, so delta K = int (dF + F_x delta x) dt along the ray of fixed label.  All responses are periodic functions times exp(lam t); the periodic part is printed.
Control 'shift': V=h_t+x h_x times exp(b(t)) is the same solution with a neighboring ray called C. Then delta K at fixed label = -const * dK_c/d eta, exactly, so int delta K (-d eta) = const*(K_c(t)-K_c(0)). This form has no time derivative; K_c is the integral of F along the ray.
usage: clock.py names   (reads ../domination/data/*.npz)"""
import numpy as np, os, sys
from scipy.interpolate import CubicSpline
D0=os.path.dirname(os.path.abspath(__file__))+'/../domination/data/'
def run(nm,shift,tol=1e-5):
    z=np.load(D0+nm+'.npz'); h,d,A,x,t,g,Dx=(z[k] for k in ('hs','d','A','x','ts','g','Dx')); H=float(z['H']); n=len(t)-1; dt=t[1]; xi=np.r_[0,1/x[1:]]; av=lambda y:y@A.T
    th=h-av(h); G=np.exp(av(th*th*xi)*x); gb=av(G); gC=gb[:,-1:]; B=gb/gC; a=(G/gb-1)[:,-1]; cg=np.r_[0,np.cumsum((a[1:]+a[:-1])/2*dt)]; bH=H-cg[-1]
    if shift: d=(B-x)*(h@Dx.T)+(G/gC-B)*th*xi+x*(h@Dx.T); g=np.exp(t-cg)
    lam=np.log(g[-1]/g[0])/H; w=(g*np.exp(-lam*t))[:,None]; ta=d-av(d); Q=av(2*th*ta*xi)*x; dl=av(G*Q)/gb*w; q=(Q*w-dl)[:,-1]
    sg=1. if shift else np.sign(q.sum()); dl,q=sg*dl,sg*q; dB=B*(dl-dl[:,-1:]); nx=len(x)
    F=(G-gb)/gC*xi; dF=sg*((G*Q)*w)*xi/gC-gb*dl*xi/gC-F*dl[:,-1:]; cF=CubicSpline(x,F.T).c; ce=CubicSpline(x,dF.T).c; cB=CubicSpline(x,B.T).c; cd=CubicSpline(x,dB.T).c
    def ev(c,i,X,der=False):
        j=np.clip(np.searchsorted(x,X,side='right')-1,0,nx-2); s=X-x[j]; c=c[:,j,i%n]
        return (3*c[0]*s+2*c[1])*s+c[2] if der else ((c[0]*s+c[1])*s+c[2])*s+c[3]
    b=lambda i:(i//n)*bH+(i%n)*dt-cg[i%n]
    I=np.arange(n); Z=np.zeros((7,n)); Z[2]=1.; KF=np.zeros(n); cb=lambda i:(i//n)*cg[-1]+cg[i%n]; K2=np.zeros(n); es=lambda s:np.exp(-lam*s); i=I.copy(); le=np.zeros(n); D=np.zeros(n); done=np.zeros(n,bool); s=0.; k2=-2*dt
    # Z = x, E (delta x, zero at the center time), Y (homogeneous), int F_s, int F_x E, int F_x Y ; time-t0 amplitude 1
    def f(i,Z,s):
        X=Z[0]; bx=1-ev(cB,i,X,True); Fx=ev(cF,i,X,True); return np.array([X-ev(cB,i,X),Z[1]*bx-es(s)*ev(cd,i,X),Z[2]*bx,es(s)*ev(ce,i,X),Fx*Z[1],Fx*Z[2],ev(cF,i,X)])
    while not done.all():
        p=f(i,Z,s); r=f(i-1,Z+k2/2*p,s+dt); u=f(i-1,Z+k2/2*r,s+dt); v=f(i-2,Z+k2*u,s+2*dt)
        Z=Z+k2/6*(p+2*r+2*u+v); i=i-2; s+=2*dt; X=Z[0]
        m=(~done)&(1-X<tol); le[m]=(np.log(1-X)-b(i))[m]; D[m]=(-Z[1]/(1-X))[m]; K2[m]=(-(Z[3]+Z[4]-Z[5]*Z[1]/Z[2]))[m]; KF[m]=(cb(i)-Z[6])[m]; done|=m; Z[0]=np.minimum(X,1-1e-12)
        assert s<30*H+60
    T=t[:n]; kap=cg[-1]/H; fr=np.fft.fftfreq(n,1/n)*2*np.pi/H; dd=lambda y:np.real(np.fft.ifft(1j*fr*(abs(np.fft.fftfreq(n,1/n))<n/2)*np.fft.fft(y)))
    pe=le+(1-kap)*T; e=(1-kap)-dd(pe); K1=dd(np.log(gC[:n,0]))+1-e+dd(e)/e     # K' = dK/dt
    dKt=dl[:n,-1]+D-(dd(D)+lam*D)/e; dK=dKt+K1*D/e
    return dict(T=T,KF=KF,H=H,lam=lam,kap=kap,e=e,K2=K2,K1=K1,D=D,dK=dK,pe=pe,q=q[:n])
if __name__=='__main__':
    for nm in sys.argv[1:]:
        s=run(nm,True); et=np.exp(s['pe']-(1-s['kap'])*s['T']); y=s['K2']*np.exp((1-s['kap'])*s['T']); I=np.r_[0,np.cumsum((y[1:]+y[:-1])/2*(et[:-1]-et[1:]))]; J=s['KF']-s['KF'][0]; c=(I@J)/(J@J); err=abs(I-c*J)/np.ptp(J)
        r=run(nm,False); k,k1=r['K2'],r['dK']; u=np.sort(abs(k-k1))
        assert abs(c-1)<.02 and err.max()<.02 and (r['q']>0).all()
        print('%-9s kappa %.4f rate %.4f rate/(1-kappa) %.2f | control: const %.4f, error median %.0e max %.0e | delta K_c: min %+.2e max %+.2e, positive at all phases: %s; method 1 minus method 2: median %.0e, 90%% %.0e, max %.0e | dK_c/dt along the background %.2f..%.2f, share < 0: %.2f'%(nm,r['kap'],r['lam'],r['lam']/(1-r['kap']),c,np.median(err),err.max(),k.min(),k.max(),(k>0).all(),np.median(u),u[int(.9*len(u))],u[-1],r['K1'].min(),r['K1'].max(),(r['K1']<0).mean()),flush=True)
