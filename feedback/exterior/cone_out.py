"""Kasner (-1,2,2)/3, collapse t->0. Outgoing null cone from an invariant section of N: area density D^2 along each generator and sign of its expansion.
Section of N: t^(2/3)(1+A r1^2+B x1^2)=1, (x1,r1) = projection to t=1 along the homothety (A=B=0: cut t=1)."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
Gx,Gw=np.polynomial.legendre.leggauss(60)
def grad(c1,c2,ta,tb):
    """int_ta^tb grad_c (c1^2 s^(2/3)+c2^2 s^(-4/3))^(1/2) ds; with s=z^3 the integrand is 3 (c1^2 z^6+c2^2)^(1/2)"""
    za,zb=ta**(1/3),tb**(1/3); x=y=0
    e=np.linspace(za,zb,3) if za>.2*zb else np.r_[za,np.geomspace(max(za,1e-7*zb)*1.0001,zb,30)]
    for u,v in zip(e[:-1],e[1:]):
        z=(u+v)/2+(v-u)/2*Gx; w=Gw*(v-u)/2; f=np.sqrt(c1**2*z**6+c2**2)
        x+=(w*3*c1*z**6/f).sum(); y+=(w*3*c2/f).sum()
    return x,y
def run(A,B,n):
    al=np.linspace(0,np.pi/2,n); ph=np.arctan2(np.sin(al)**3,np.cos(al)**3)
    G=lambda f,a,b: grad(np.cos(f),np.sin(f),a,b)
    p1=np.array([G(f,0,1) for f in ph]); 
    # section point = image of p1 under the homothety to time t0; its N-generator has covector angle ph0
    t0=(1+A*p1[:,1]**2+B*p1[:,0]**2)**-1.5
    P=np.c_[p1[:,0]*t0**(4/3),p1[:,1]*t0**(1/3)]; ph=np.arctan2(np.sin(ph)*t0,np.cos(ph))
    m=60
    def d(q,s0,s1): return CubicSpline(np.r_[-al[m:0:-1],al,np.pi-al[-2:-m-2:-1]],np.r_[s0*q[m:0:-1],q,s1*q[-2:-m-2:-1]])(al,1)
    dt,dx,dr=d(t0,1,1),d(P[:,0],1,-1),d(P[:,1],-1,1); cp=np.zeros(n); cp[-1]=np.pi/2
    for i in range(1,n-1):
        T=t0[i]; f=lambda s: np.sqrt(np.cos(s)**2*T**(2/3)+np.sin(s)**2*T**(-4/3))*dt[i]+np.cos(s)*dx[i]+np.sin(s)*dr[i]
        if abs(dt[i])<1e-13: cp[i]=ph[i]; continue
        s=np.linspace(ph[i]-np.pi+1e-3,ph[i]+np.pi-1e-3,20000); F=f(s); k=np.where(F[:-1]*F[1:]<0)[0]; k=k[np.argmin(abs(s[k]-ph[i]))]; cp[i]=brentq(f,s[k],s[k+1],xtol=1e-15)   # the root ph+-pi is the generator of N itself
    tau=np.r_[np.arange(0,.05,.005),np.geomspace(.05,8,70)]; D2=[]
    for s in tau:
        t=t0*np.exp(-s); Q=np.array([G(f,a,b) if s>0 else (0,0) for f,a,b in zip(cp,t,t0)]); X,R=(P+Q).T
        Xa,Ra,ta=d(X,1,-1),d(R,-1,1),d(t,1,1); rr=np.r_[Ra[0],R[1:]/np.sin(al[1:])]
        D2.append(t**(2/3)*rr*np.sqrt(np.maximum(t**(-2/3)*Xa**2+t**(4/3)*Ra**2-ta**2,0)))
    D2=np.array(D2); return al,tau,D2,np.gradient(np.log(D2),tau,axis=0)
if __name__=='__main__':
  for A,B in ((0,0),(1/6,.3)):
    for n in (161,321):
        al,tau,D2,th=run(A,B,n); ip=[0,(n-1)//40,(n-1)//8,(n-1)//4,(n-1)//2,3*(n-1)//4,17*(n-1)//18]; N=17*(n-1)//18+1   # last nodes: label degenerates at the equator
        print('section A=%.3f B=%.3f n=%d; labels (deg)'%(A,B,n),np.round(np.degrees(al[ip]),1))
        for s in (.01,.3,1,2,4,7):
            j=np.argmin(abs(tau-s)); D=np.sqrt(D2[:,0]); print('  tau %.2f dlogD2/dtau'%tau[j],np.round(th[j][ip],4),' max %.4f'%th[j][:N].max(),' pole: dD/d(affine) from start %.6f'%((D[j]-D[0])/(1-np.exp(-2*tau[j]/3))))
