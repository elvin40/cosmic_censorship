"""Central blueshift profile of the echoing solutions, independent of the K-integral of sharp2/diag.py.
Each ray is integrated BACKWARD from its arrival (x=0, t=T) to x->1; label p=(1-x) exp(-t+gamma(t)), gamma=int a_C dt.
K_c is taken from the center only: e^{-K_c}=e^{-T} G(T,0) dT/dp (no integral of K along the ray). args: solution file tag"""
import sys,os,numpy as np
from scipy.interpolate import RectBivariateSpline,CubicSpline
F=os.path.dirname(os.path.abspath(__file__));tag=sys.argv[1]
fold,fn={'1':('second','sol/thr_two.npz'),'2':('second','sol/second_K64.npz'),'2b':('second','sol/second_K48.npz'),'3':('third','sol/third_K32.npz'),'3b':('third','sol/P3a_K40.npz')}[tag]
os.chdir(F+'/../'+fold);sys.path.insert(0,F+'/../'+fold)
if fold=='third':
    from twom import loadm;from load import sample;s,u=loadm(fn);ts=s.ts
else:
    from load import load,sample;s,u=load(fn);ts=s.tau
nx=120;x=np.r_[0,np.sort((1-np.cos(np.pi*(np.arange(nx)+.5)/nx))/2),1];h,ph,G,B=sample(s,u,x);H=float(u[-1])
t0=np.asarray(ts)*H;o=np.argsort(t0%H);T0=(t0%H)[o];per=np.concatenate([T0+k*H for k in range(-1,3)])
S=lambda f:RectBivariateSpline(per,x,np.vstack([f[o]]*4),kx=5,ky=5)
sB=S(B);a=(G/B-1)[o,-1];am=CubicSpline(np.r_[T0,T0[0]+H],np.r_[a,a[0]],bc_type='periodic');mean=am.integrate(T0[0],T0[0]+H)/H
G0=CubicSpline(np.r_[T0,T0[0]+H],np.r_[G[o,0],G[o[0],0]],bc_type='periodic')
ga=lambda t:np.array([am.integrate(0,q) for q in t])       # periodic extrapolation built in
for N,dt in ((400,2e-3),(800,1e-3)):
    T=np.linspace(0,H,N,endpoint=False);X=0*T;tt=T.copy();n=int(14/(1-mean)/dt/ (1. if mean<.5 else 1.))
    f=lambda t,X:X-sB.ev(t%H,np.clip(X,0,1))
    for _ in range(n):
        k1=f(tt,X);k2=f(tt-dt/2,X-dt/2*k1);k3=f(tt-dt/2,X-dt/2*k2);k4=f(tt-dt,X-dt*k3);X=X-dt/6*(k1+2*k2+2*k3+k4);tt=tt-dt
        if (1-X).min()<1e-7: break
    lp=np.log(1-X)-tt+ga(tt)                              # log of label distance; lp(T+H)=lp(T)-(1-mean)H
    q=lp+(1-mean)*T;fq=np.fft.rfft(q);k=2j*np.pi*np.fft.rfftfreq(N,H/N);cut=min(N//3,120);fq[cut:]=0;d1=np.fft.irfft(fq*k,N)-(1-mean)   # d lp/dT <0
    Kc=T-np.log(G0(T))-np.log(np.exp(-0*T)/(-d1*1))+lp       # e^{-K}=e^{-T}G dT/dp, dT/dp=1/(p*d1) in absolute value ->  K=T-logG+log(p|d1|)
    qk=Kc-mean*T;fk=np.fft.rfft(qk);fk[cut:]=0;dK=np.fft.irfft(fk*k,N)+mean      # dK/dT
    Sc=dK/(-d1);w=-d1/np.sum(-d1)                            # S=dK/d(-log p)= -eta k'
    P=np.concatenate([Kc,Kc+mean*H]);dec=max(P[i]-P[i:i+N].min() for i in range(N))
    print(tag,'N',N,'H %.6f <a> %.6f beta %.4f'%(H,mean,mean/(1-mean)),'| S min %.4f mean %.4f max %.4f share<0 %.3f | largest decrease of K_c %.4f | max 1-x at stop %.1e'%(Sc.min(),(Sc*w).sum(),Sc.max(),w[Sc<0].sum(),dec,(1-X).max()),flush=True)
