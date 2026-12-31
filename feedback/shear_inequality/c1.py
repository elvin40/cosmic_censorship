"""(I) on exact vertices g_eps (eps=0 Kasner) and g_2. Outgoing cones launched from the section {eta=1} of N.
Reduced null flow (p_phi=0): rho'=pr, z'=V pz, eta'=-pe, ds=P dlam. D^4 = det of the section metric."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
e,r=sp.symbols('e r',positive=True)
def model(name,par):
    if name=='geps':
        q=sp.nsimplify(par); G=e**4+q*q*r**4; H=e**2+q*q*r**2; P=G; V=e**6+q*q*r**6; W=r*e; A=q*r**2*e**2*(r**2-e**2)/H
        gpp=H/G*A**2+W**2*G/H; gpz=H/G*A; gzz=H/G; F=-q*(r**2-e**2)
    else:
        a=-sp.sqrt(sp.Rational(3,2)); S=2*(e*e+r*r); W=8*e*r*(e*e+r*r); P=8*S**(2*a*a-2*a); V=P*S**(-2*a)
        gpp=S**(-2*a)*W**2; gpz=0*e; gzz=S**(2*a); F=0*e
    L=[P,V,sp.diff(V,e),sp.diff(V,r),sp.diff(V,e,2),sp.diff(V,e,r),sp.diff(V,r,2),gpp,gpz,gzz,F,sp.diff(F,e),sp.diff(F,r)]
    return [sp.lambdify((e,r),x,'math') for x in L]
def N_section(M,ks):
    out=[]
    for k in ks:
        def f(l,y):
            V,Ve,Vr=M[1](y[0],y[1]),M[2](y[0],y[1]),M[3](y[0],y[1]); return [y[3],y[4],V,.5*Ve,-.5*Vr]
        ev=lambda l,y:y[0]-1
        ev.terminal=True
        s=solve_ivp(f,(0,50/k+50),[1e-9,1e-9,0,k,k],rtol=1e-11,atol=1e-14,events=ev,method='DOP853'); out.append(s.y[1:3,-1])
    return np.array(out).T
def cone(M,ro,zz,dro,dz,ddro,ddz,ends):
    sg=1. if dz*ro-dro*zz>0 else -1.
    pr,pz,dpr,dpz=sg*dz,-sg*dro,sg*ddz,-sg*ddro
    V=M[1](1.,ro); pe=np.sqrt(pr**2+V*pz**2); dpe=(pr*dpr+V*pz*dpz+.5*M[3](1.,ro)*dro*pz**2)/pe
    y0=np.array([1,ro,zz,0,pe,pr,0,dro,dz,0,dpe,dpr,0,0],float)
    def flow(y):
        E,R,_,_,pe,pr,dE,dR,dZ,dF,dpe,dpr=y[:12]; V,Ve,Vr,Vee,Ver,Vrr=[M[i](E,R) for i in range(1,7)]; F,Fe,Fr=[M[i](E,R) for i in(10,11,12)]
        return np.array([-pe,pr,V*pz,F*pz,-.5*Ve*pz**2,-.5*Vr*pz**2,-dpe,dpr,(Ve*dE+Vr*dR)*pz+V*dpz,F*dpz+(Fe*dE+Fr*dR)*pz,
          -.5*(Vee*dE+Ver*dR)*pz**2-Ve*pz*dpz,-.5*(Ver*dE+Vrr*dR)*pz**2-Vr*pz*dpz])
    def sec(y):
        v=flow(y); E,R=y[:2]; P,gpp,gpz,gzz=[M[i](E,R) for i in(0,7,8,9)]; c=y[6]/v[0]
        tr,tz,tf=y[7]-c*v[1],y[8]-c*v[2],y[9]-c*v[3]
        return np.array([[gpp,gpp*tf+gpz*tz],[gpp*tf+gpz*tz,gpp*tf**2+2*gpz*tf*tz+gzz*tz**2+P*tr**2]])
    def chi(y):
        y=y[:12]; v=flow(y); d=3e-4*abs(y[0]/v[0])
        def st(h):
            a=flow(y); b=flow(y+h/2*a); c=flow(y+h/2*b); g=flow(y+h*c); return sec(y+h/6*(a+2*b+2*c+g))
        P=M[0](y[0],y[1]); g0=sec(y); dg=(8*(st(d)-st(-d))-(st(2*d)-st(-2*d)))/(12*d)/P
        X=.5*np.linalg.solve(g0,dg); th=np.trace(X); T=X-th/2*np.eye(2); return max(np.linalg.det(g0),1e-300)**.25,th,np.trace(T@T),P
    def rhs(l,y):
        D,th,s2,P=chi(y); return np.r_[flow(y),P,.5*s2*D*P]
    evs=[(lambda E:(lambda l,y:y[0]-E))(E) for E in ends]; evs[-1].terminal=True
    foc=lambda l,y:np.linalg.det(sec(y[:12]))**.25-1e-2*D0
    foc.terminal=True
    D0,t0,_,_=chi(y0); s=solve_ivp(rhs,(0,1e3),y0,rtol=1e-8,atol=1e-11,events=evs+[foc],method='DOP853')
    out=[]
    for i in range(len(ends)):
        y=s.y_events[i][0] if len(s.t_events[i]) else s.y[:,-1]; D1,t1,_,_=chi(y); out.append((y[13],.5*t1*D1,y[0]))
    return .5*t0*D0,out
for name,par in(('geps',0),('geps',.3),('geps',1.),('geps',2.),('g2',0)):
    M=model(name,par); t=np.linspace(*((np.log(.02),np.log(60)) if name=='geps' else (np.log(2.),np.log(3e5))),140); R,Z=N_section(M,np.exp(t))
    cr,cz=CubicSpline(t,R),CubicSpline(t,Z); print('==',name,par,'N section rho %.3f..%.3f z %.3f..%.3f'%(R.min(),R.max(),Z.min(),Z.max()))
    ends=(.6,.36,.2,.1,.05); T=[]
    for x in t[[2,15,30,45,60,75,90,105,120,137]]:
        a0,o=cone(M,*[float(c(x,n)) for n in(0,1,2) for c in(cr,cz)],ends); T.append((float(cr(x)),a0,o))
    for i,E in enumerate(ends): print(' eta=%.2f: min over generators of (LHS-RHS)/(LHS+|RHS|) = %.4f; max |Raychaudhuri error| %.1e'%(E,min((q[2][i][0]-q[1])/(q[2][i][0]+abs(q[1])) for q in T),max(abs(q[1]-q[2][i][0]-q[2][i][1])/(abs(q[1])+q[2][i][0]) for q in T)))
    for q in T: print('   rho0 %.3f RHS=D\'(0) %8.4f  LHS at eta=.1: %8.4f (eta reached %.3f)'%(q[0],q[1],q[2][3][0],q[2][3][2]))
