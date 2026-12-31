"""Homogeneous criterion on the null slice r=u(x)=x^T A x (|a|=2|Cx|, C=A+JM).  b=grad H+B, curl b=-4S, X=D+Cx.b.
Trapped iff X[(1+trC/2)w+Cx.grad w-div b+4u]>0, w=|b|^2/X.  Family b=b_D+t grad q, X=t p, Cx.b_D=-D, Cx.grad q=p:
G0+G1 t+G2 t^2>0 for all real t."""
import numpy as np
from scipy.optimize import minimize
import os
N=int(os.environ.get('HN',64)); ph=np.arange(N)*2*np.pi/N; cs,sn=np.cos(ph),np.sin(ph)
kk=np.fft.fftfreq(N,1/N); kk[N//2]=0
DM=np.real(np.fft.ifft(1j*kk[:,None]*np.fft.fft(np.eye(N),axis=0),axis=0))
J=np.array([[0,-1.],[1,0]])
def ck(ep,k): return np.sqrt((1-k*k)*(k*k+4*ep*ep)/(4*(1+ep*ep)))
def setup(ep,k,s=1):
    c=ck(ep,k); K=s*k; z=c*(ep-1j)/(K-2j*ep) if (K or ep) else 0; a=(1+K)/2
    A=np.array([[a+z.real,z.imag-c],[z.imag-c,a-z.real]]); M=np.diag([ep+c,ep-c]); return c,A,A+J@M
class Hom:
    def __init__(s,ep,k,sg=1):
        s.c,s.A,s.C=c,A,C=setup(ep,k,sg); s.tr=np.trace(C); e=np.stack([cs,sn]); t=np.stack([-sn,cs]); s.e,s.t=e,t; Ce=C@e
        s.cr=(e*Ce).sum(0); s.cp=(t*Ce).sum(0); s.u=(e*(A@e)).sum(0); al,be=ep+c,ep-c; s.S=al*cs**2+be*sn**2; s.D=s.u**2+s.S**2
        By=-4*(al*cs**3/3+be*cs*sn**2); s.B=np.stack([0*By,By]); s.divB=-8*be*cs*sn
        s.inv=np.linalg.inv(np.diag(4*s.cr)+s.cp[:,None]*DM); s.HD=s.inv@(-s.D-(Ce*s.B).sum(0)); s.bD=s.grad(s.HD,4)+s.B; s.dD=s.lap(s.HD,4)+s.divB
    def grad(s,f,n): return n*f*s.e+(DM@f)*s.t
    def lap(s,f,n): return n*n*f+DM@(DM@f)
    def tr_(s,f,n): return n*s.cr*f+s.cp*(DM@f)     # Cx.grad
    def G(s,p):
        q=s.inv@p; gq=s.grad(q,4); T=lambda z:(1+s.tr/2)*z+s.tr_(z,2)
        return T((s.bD**2).sum(0)/p), T(2*(s.bD*gq).sum(0)/p)-s.dD+4*s.u, T((gq**2).sum(0)/p)-s.lap(q,4),q
    def margin(s,th):
        n=len(th)//2; lp=sum(th[2*j]*np.cos(2*(j+1)*ph)+th[2*j+1]*np.sin(2*(j+1)*ph) for j in range(n)); p=np.exp(lp)
        g0,g1,g2,q=s.G(p); 
        m0=(g0/(s.bD**2).sum(0)*p).min(); m2=(g2/ (s.grad(q,4)**2).sum(0)*p).min()
        if m0<=0 or m2<=0: return min(m0,m2)-1
        return (1-np.abs(g1)/(2*np.sqrt(g0*g2))).min()
def opt(h,x0,n=6):
    b=(h.margin(x0),x0)
    for sc in (.2,.05,.2,.05):
        x=minimize(lambda x:-h.margin(x),b[1],method='Nelder-Mead',options=dict(maxfev=6000,adaptive=True,initial_simplex=np.vstack([b[1],b[1]+sc*np.eye(len(x0))]))).x
        if h.margin(x)>b[0]: b=(h.margin(x),x)
    return b
if __name__=='__main__':
    for ep in (0,.2,.4,.5,.7,1,2,5,20):
        x=np.zeros(6)
        kmin=np.sqrt(max(0,(1-4*ep*ep)/2))
        for f in (1,.8,.6,.4,.2,.05,0):
            k=kmin+f*(1-kmin); h=Hom(ep,k); m0=h.margin(np.zeros(6)); m,x=opt(h,x); print(ep,'k',round(k,3),'c/c*',round(h.c/ck(ep,kmin),4),'eigC',np.round(np.linalg.eigvals(h.C)[0],3),'p=1:',round(m0,3),'opt',round(m,3),np.round(x,2),flush=True)
