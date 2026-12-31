"""Same test for exactly self-similar interiors phi=k*U+Phi(x) (k-family), and the homogeneous case k^2=1/3 against the closed form. S(p,q)=|p|(d_p+d_q)K*. Also concavity of exp(-K*) along diagonals."""
import numpy as np
from scipy.integrate import solve_ivp
def interior(k2,y1=1e-7):
    k=np.sqrt(k2)
    def f(l,Y):   # l=log z, z=r/(-u); H,Ph,lg,gb
        z=np.exp(l);H,P,lg,b=Y;g=np.exp(lg);th=H-P;return [z*((g-b)*th/(2*z)-k)/(z-b/2),th,th*th,g-b]
    z0=1e-4;ev=lambda l,Y:Y[3]/2-np.exp(l)-y1;ev.terminal=True
    s=solve_ivp(f,(np.log(z0),5),[2*k*z0,k*z0,2*(k*z0)**2*.25,1+k*k*z0**2/6],events=ev,rtol=1e-11,atol=1e-13,dense_output=True);return s
if __name__=='__main__':
  for k2 in (.05,.1,.2,.3,1/3,.4,.57613):
    s=interior(k2);zc=s.y[3,-1]/2;a=np.exp(s.y[2,-1])/s.y[3,-1]-1   # cone
    # rays in x=z/zc: dx/dt=x-B(x), dK/dt=(G-B)/x with t=-log r_C=U+const
    def fld(x): Y=s.sol(np.log(np.maximum(x*zc,1e-4)));return np.exp(Y[2])/s.y[3,-1],Y[3]/s.y[3,-1]
    e=1e-5
    def g(t,Y): X=np.clip(Y[0],0,1);G,B=fld(X);return [X-B,(G-B)/max(X,1e-4),-1+(G-B)/max(X,1e-4)*0]
    ev=lambda t,Y:Y[0]-1e-6;ev.terminal=True
    r=solve_ivp(g,(0,400),[1-e,0,0],events=ev,rtol=1e-10,atol=1e-12,dense_output=True);T=r.t[-1];KA=r.y[1,-1]
    # one ray gives all: ray with label q=-e*exp(-l), started later by l/(1-a) in the linear region: x_q(t)=x(t-l/(1-a)), K_q(t)=K(t-l/(1-a))+a*l/(1-a)
    # cone p: t=T(p)=T+lp/(1-a). K*(p,q)=K(T-(lq-lp)/(1-a))+a*lq/(1-a)
    d=np.linspace(0,min(6,(T-3)*(1-a)),1500);Kd=np.array([r.sol(T-x/(1-a))[1] for x in d])+a*d/(1-a)   # K*(p,q) at lp=0, d=lq-lp; scaling adds beta*lp
    be=a/(1-a);Kd1=np.gradient(Kd,d);S=(be-Kd1)+np.exp(d)*Kd1   # |p|K_p=dK/dlp|_lq = beta - Kd' ; |p|K_q=e^{d} Kd'
    out=(S[2:-2].min(),d[2+S[2:-2].argmin()])
    print('k2 %.5f a %.5f beta %.4f  S(diagonal) %.4f  min S %.5f at |q|/|p| %.3f, max %.3f'%(k2,a,be,S[1],out[0],np.exp(-out[1]),S[2:-2].max()),end='')
    if abs(k2-1/3)<1e-9:
        Q=np.exp(-d);ex=(4/(1+3*Q)-1/(1+Q));print('  closed form: max diff %.1e'%np.abs(S-ex)[2:-2].max(),end='')
    # concavity of F along diagonal: G(tau)=F(p+tau,q+tau); F=|p|^beta*exp(-Kd(d))
    from scipy.interpolate import CubicSpline;C=CubicSpline(d,Kd);w=[]
    for q in (.02,.1,.3,.6,.9):
        tau=np.linspace(-min(3,.5),q*.98,1500);P=1-tau;QQ=q-tau;dd=np.log(P/QQ);F=P**be*np.exp(-C(dd));G=np.gradient(np.gradient(F,tau),tau)[20:-20];w.append(round(float((G*(QQ[20:-20])**2/F[20:-20]).max()),4))
    print('  max q^2F\'\'/F on diagonals',w)
