"""Cylindrical vacuum: g=e^{2(gam-psi)}(-dT^2+dR^2)+e^{2psi}(dz+A dphi)^2+R^2 e^{-2psi}dphi^2, regular axis. Polarized: A=0 (om=0). Twist added on the slice T=0 with the same psi, psi_T.
Outgoing cone of an axis point, direction orthogonal to z (closed form): D^2=R e^{2psi_a} int e^{2gam-4psi}(1+A^2 e^{4psi}/R^2)dT, s=e^{psi_a} int e^{2(gam-psi)}dT.
Diamond: area of (future cone of o) cap (past cone of p), o,p on the axis, all angles."""
import numpy as np,numba as nb
from scipy.optimize import brentq
from scipy.interpolate import RectBivariateSpline as RB,CubicSpline as CS
@nb.njit(cache=True)
def d1(f,h,s,o):                       # 4th order, parity s at R=0
    N=len(f)
    for i in range(N):
        a=f[i-2] if i>1 else s*f[2-i];b=f[i-1] if i>0 else s*f[1]
        if i<N-2: o[i]=(a-8*b+8*f[i+1]-f[i+2])/12/h
        else: o[i]=0.
@nb.njit(cache=True)
def d2(f,h,o):
    N=len(f)
    for i in range(N):
        a=f[i-2] if i>1 else f[2-i];b=f[i-1] if i>0 else f[1]
        if i<N-2: o[i]=(-a+16*b-30*f[i]+16*f[i+1]-f[i+2])/12/h/h
        else: o[i]=0.
@nb.njit(cache=True)
def rhs(U,h,o):
    p,pt,w,wt=U;N=len(p);pr=np.zeros(N);wr=np.zeros(N);prr=np.zeros(N);wrr=np.zeros(N);d1(p,h,1.,pr);d1(w,h,1.,wr);d2(p,h,prr);d2(w,h,wrr)
    for i in range(N):
        R=i*h;a=pr[i]/R if i else prr[0];b=wr[i]/R if i else wrr[0];e=np.exp(-4*p[i])
        o[0,i]=pt[i];o[1,i]=prr[i]+a-.5*e*(wt[i]**2-wr[i]**2);o[2,i]=wt[i];o[3,i]=wrr[i]+b+4*(pt[i]*wt[i]-pr[i]*wr[i])
@nb.njit(cache=True)
def evo(U,h,n):
    N=U.shape[1];S=np.zeros((n+1,4,N));S[0]=U;k=np.zeros((4,4,N));dt=h/2
    for m in range(n):
        for _ in range(2):
            rhs(U,h,k[0]);rhs(U+dt/2*k[0],h,k[1]);rhs(U+dt/2*k[1],h,k[2]);rhs(U+dt*k[2],h,k[3]);U=U+dt/6*(k[0]+2*k[1]+2*k[2]+k[3])
        S[m+1]=U
    return S
class Sol:
    def __init__(s,R,psi,psit,om,omt,Tm):
        h=R[1]-R[0];s.R=R;s.h=h;n=int(round(Tm/h));S=evo(np.array([psi,psit,om,omt]),h,n);s.T=np.arange(n+1)*h;s.psi=S[:,0];D=np.zeros_like(S[:,0]);W=D.copy()
        for m in range(n+1): d1(S[m,0],h,1.,D[m]);d1(S[m,2],h,1.,W[m])
        e=np.exp(-4*S[:,0]);cum=lambda f:np.c_[np.zeros(n+1),np.cumsum(np.c_[(9*f[:,0]+19*f[:,1]-5*f[:,2]+f[:,3])/24,(13*(f[:,1:-2]+f[:,2:-1])-f[:,:-3]-f[:,3:])/24,(f[:,-1]+f[:,-2])/2],1)*h]
        s.gam=cum(R*(S[:,1]**2+D**2+e/4*(S[:,3]**2+W**2)));A=cum(R*e*S[:,3]);s.B=np.zeros_like(A);s.B[:,1:]=(A[:,1:]/R[1:])**2   # A^2/R^2
    def tau(s): return CS(s.T,np.exp(-s.psi[:,0])).antiderivative()
    def equator(s,m0,n=None):
        """outgoing ray from the axis at T=T[m0]; returns s, D"""
        n=n or min(len(s.T)-m0,len(s.R)-8);i=np.arange(n);p,g,B=s.psi[m0+i,i],s.gam[m0+i,i],s.B[m0+i,i];x=i*s.h;a=p[0];I=lambda f:np.r_[0,CS(x,f).antiderivative()(x[1:])]
        S=np.exp(a)*I(np.exp(2*(g-p)));Z=I(np.exp(2*g-4*p)*(1+B*np.exp(4*p)));return S,np.sqrt(np.exp(2*a)*x*Z)
    def cone(s,m0,sg,th,n):
        """null rays from axis point T[m0], future (sg=1)/past (-1), polar angles th; R,z at T[m0]+sg*j*h"""
        if not hasattr(s,'sp'): q=lambda f:RB(s.T,s.R,f,kx=3,ky=3);s.V=np.exp(2*(s.gam-2*s.psi))*(1+s.B*np.exp(4*s.psi));s.sp=q(s.V)
        a=s.psi[m0,0];k=np.cos(th)*np.exp(a);E=np.exp(-a)*np.ones_like(th);h=s.h/2 if 0 else s.h
        # H=-p_T^2+p_R^2+k^2 V=0 ; dR/dT=p_R/p_T, dz/dT=k V/p_T, dp_R/dT=-k^2 V_R/(2p_T), p_T^2=p_R^2+k^2V
        y=np.array([0*th,0*th,np.sin(th)*np.exp(-a)]);T=s.T[m0];O=[y]
        def f(T,y):
            R=np.abs(y[0]);V=s.sp.ev(np.clip(T,0,s.T[-1])+0*R,R);Vr=s.sp.ev(np.clip(T,0,s.T[-1])+0*R,R,dy=1);pT=np.sqrt(y[2]**2+k*k*V);return np.array([y[2]/pT,k*V/pT,-k*k*Vr/2/pT])
        for j in range(n):
            k1=f(T,y);k2=f(T+sg*h/2,y+h/2*k1);k3=f(T+sg*h/2,y+h/2*k2);k4=f(T+sg*h,y+h*k3)
            # past cone: reversed time parameter j*h, same form because H is even in p_T
            y=y+h/6*(k1+2*k2+2*k3+k4);T+=sg*h;O.append(y)
        return np.array(O)
    def diamond(s,m0,m1,n=24):
        x,w=np.polynomial.legendre.leggauss(n);th=np.arccos((x+1)/2);nm=m1-m0;F=s.cone(m0,1,th,nm);P=s.cone(m1,-1,th,nm)[::-1];Ts=s.T[m0:m1+1]
        # curves at each T: chebyshev in c=cos(polar angle of (R,z))^2 -> radius
        from numpy.polynomial import polynomial as Po,chebyshev as C
        j0,j1=int(.25*nm),int(.75*nm);js=np.arange(j0,j1+1);xx=[];ci=(x+1)/2;q=2*ci**2-1;deg=n//2;G=np.zeros((len(js),n))
        for a,j in enumerate(js):
            r=[]
            for Y in (F[j],P[j]): R_,z=Y[0],Y[1];rad=np.hypot(R_,z);c2=2*(z/rad)**2-1;r.append(C.chebval(q,C.chebfit(c2,rad,deg)))
            G[a]=r[0]-r[1];xx.append(r[0])
        xx=np.array(xx);Tc=np.zeros(n);rc=np.zeros(n)
        for i in range(n):
            g=CS(Ts[js],G[:,i]);Tc[i]=brentq(g,Ts[js[0]],Ts[js[-1]],xtol=1e-14) if G[0,i]*G[-1,i]<0 else np.nan;rc[i]=CS(Ts[js],xx[:,i])(Tc[i])
        cT=C.chebfit(q,Tc,deg);cr=C.chebfit(q,rc,deg);sn=np.sqrt(1-ci**2);dq=4*ci;Tq,rq=C.chebval(q,cT),C.chebval(q,cr);dT,dr=C.chebval(q,C.chebder(cT))*dq,C.chebval(q,C.chebder(cr))*dq # d/dci
        R=rq*sn;dz=dr*ci+rq;dR=dr*sn-rq*ci/sn;ip=lambda f:RB(s.T,s.R,f).ev(Tq,R);p,g,B=ip(s.psi),ip(s.gam),ip(s.B)
        pp=R*R*(np.exp(2*p)*B+np.exp(-2*p));d=R*R*dz**2+pp*np.exp(2*(g-p))*(dR**2-dT**2);return 4*np.pi*(w/2*np.sqrt(d)).sum(),np.abs(C.chebval(q,cT)-Tc).max()
if __name__=='__main__':
    for N in (401,801):
        R=np.linspace(0,8,N);h=R[1];G=lambda c,w:np.exp(-((R-c)/w)**2)+np.exp(-((R+c)/w)**2)
        for e in (0.,.5):
            S=Sol(R,.4*G(1.2,.5),0*R,e*G(1.5,.6),0*R,5.);s,D=S.equator(int(round(1.2/h)),int(round(3/h)));c=CS(s,D);t=np.linspace(.3,s[-1]*.95,6);print(N,e,'D/s',np.round(D[1::len(D)//5]/s[1::len(D)//5],5),'max D\'\'',c(np.linspace(.2,s[-1]*.98,50),2).max(),'D\'\'/D',np.round(c(t,2)/c(t),4))
            m0,m1=int(round(.4/h)),int(round(3.6/h));A,r=S.diamond(m0,m1);tt=S.tau();tau=tt(S.T[m1])-tt(S.T[m0]);print('   diamond A/(pi tau^2)',A/np.pi/tau**2,'fit res',r)
