"""Discretely self-similar exteriors from periodic cone data. t=-log r on C, s=log(r/r_C(t)) along the outgoing cone t=const, all functions periodic in t.
 on C:  (1-mu)' = 1-(1+zeta^2)... i.e. kappa'=kappa(kappa-1-zeta^2), kappa=1/(1-mu), a=kappa-1;  theta0'=a theta0+zeta
 in s:  (log kappa)_s=theta^2-a ; zeta_s=-a zeta-theta ; (log w)_s=a-1, w=1 on C ; theta_t+(1-w)theta_s=w(a theta+zeta)
Marching variable log s, Fourier in t. Start from the C^2 Taylor data theta=theta0+q1 s (smooth exterior) plus an optional rough term s^eps e^(gamma-eps F) c(log x), eps=<a>/(1-<a>)."""
import numpy as np
from scipy.integrate import solve_ivp
P0=3.445452402
UP=[0.2962634507+0.0905094329j,-0.00901909339-0.02200156878j,-0.002037853110+0.00159029448j,2.55305777e-4+1.73238389e-4j,1.1239071e-5-3.6797294e-5j]  # gr-qc/0304070 cone table
def grid(n,P): return np.arange(n)*P/n
def dmat(n,P):
    k=np.fft.fftfreq(n,1/n)*2j*np.pi/P; k[n//2]=0 if n%2==0 else k[n//2]; return np.real(np.fft.ifft(k[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0)),k
def choptuik(n): t=grid(n,P0); return 2**.5*2*sum((z*np.exp(2j*np.pi*(2*k+1)*t/P0)).real for k,z in enumerate(UP))
class Cone:
    def __init__(s,ze,P):
        n=len(ze); s.n,s.P,s.t,s.ze=n,P,grid(n,P),ze; D,s.k=dmat(n,P); s.D=D; I=np.eye(n)
        s.N=np.linalg.solve(D-np.diag(1+ze**2),-np.ones(n))   # N=1-mu: N'=(1+zeta^2)N-1
        s.a=1/s.N-1; s.ab=s.a.mean(); s.th=np.linalg.solve(D-np.diag(s.a),ze); th=s.th
        Y=s.a*th+ze; s.q1=np.linalg.solve(D-np.diag(2*s.a-1),th*(th**2-1)/s.N-Y) ; s.B0=th*(th**2-1)/s.N-Y
        s.g=np.real(np.fft.ifft(np.divide(np.fft.fft(s.a-s.ab),s.k,out=np.zeros(n,complex),where=s.k!=0)))   # gamma-<a>t
def ext(c,rough=0.,phase=None,s0=1e-5,smax=25.,rtol=1e-8,atol=1e-10,store=False,harm=0.):
    n=c.n; e=c.ab/(1-c.ab); x=c.t-c.g-c.ab*c.t                       # F=t-gamma ; log x=log s-F ; amplitude e^(gamma-eps F) s^eps
    amp=np.exp(c.g+c.ab*c.t-e*x) ; lx=np.log(s0)-x; pr=(1-c.ab)*c.P
    r0=rough*amp*s0**e*(1+harm*np.cos(2*np.pi*lx/pr))if rough else 0.
    th=c.th+c.q1*s0+r0; lk=-np.log(c.N)+s0*(c.th**2-c.a); ze=c.ze-s0*(c.a*c.ze+c.th); lw=(c.a-1)*s0
    keep=np.abs(np.fft.fftfreq(n,1/n))<n/3
    def f(l,y):
        s=np.exp(l); lk,ze,lw,th=y.reshape(4,n); a=np.expm1(lk); w=np.exp(lw); tt=np.real(np.fft.ifft(c.k*keep*np.fft.fft(th)))
        return s*np.concatenate([th**2-a,-a*ze-th,a-1,(w*(a*th+ze)-tt)/(-np.expm1(lw))])
    ev=[lambda l,y:y[:n].max()-np.log(1e4),lambda l,y:y[2*n:3*n].max()+1e-7 if l>np.log(.05) else -1.]
    for q in ev:q.terminal=True
    r=solve_ivp(f,[np.log(s0),np.log(smax)],np.concatenate([lk,ze,lw,th]),method='DOP853',rtol=rtol,atol=atol,events=ev,dense_output=store)
    y=r.y[:,-1].reshape(4,n); why='trapped (mu->1)' if len(r.t_events[0]) else 'w>=1' if len(r.t_events[1]) else 'naked' if r.status==0 else 'fail'
    Y=r.y.reshape(4,n,-1); mm=1-np.exp(-Y[0].max(0)); return why,np.exp(r.t[-1]),mm.max(),dict(aFC=np.expm1(y[0]).mean(),thFC=y[3],zeFC=y[1],w=np.exp(y[2]),Y=Y,s=np.exp(r.t),sol=r.sol,drift=(np.exp(y[2])*y[1]+(1-np.exp(y[2]))*y[3]).mean(),neg=np.sign(y[3][y[0].argmax()]),tail=abs(np.fft.fft(y[3]))[n//4:n//3+1].max()/n)
