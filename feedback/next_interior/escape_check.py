"""NUMERICAL. (1) LP with n=1 and more functions; (2) test on a finer grid; (3) independent test: integrate null geodesics X'^2+L^2/R^2=T'^2 with finite-difference forces and check that l*exp(g s) does not increase. Also the k-dependent rate bound."""
from escape import *
n=1.;Kt,Kx=4,4
xs=np.concatenate([np.linspace(.02,.98,18),[1-1e-9]]); ws=np.tan(np.linspace(0,1,13)*np.pi/2*.998+.0015); P,Q=build(n,24,xs,ws,Kt,Kx)
xf=np.linspace(.004,1-1e-9,41); wf=np.tan(np.linspace(0,1,29)*np.pi/2*.998+.0015); P2,Q2=build(n,48,xf,wf,Kt,Kx)
for it in range(12):                                                                    # add the worst points of the fine grid
    g,z=best(P,Q,8,0.,1.); l=P2@z; q=Q2@z; rate=-q/l; bad=np.where((rate<g-.004)|(l<.01))[0]; print('LP: g %.4f ; fine grid (%d points): min l %.4f, min rate %.4f, violated %d'%(g,len(l),l.min(),rate.min(),len(bad)),flush=True)
    if not len(bad): break
    bad=bad[np.argsort(rate[bad])]; bad=np.unique(np.concatenate([bad[:150],bad[::max(1,len(bad)//250)]])); P,Q=np.concatenate([P,P2[bad]]),np.concatenate([Q,Q2[bad]])
gf=rate.min(); np.save('escape_z.npy',z)
r=np.random.default_rng(0)
def fld(T,X):
    s=-np.log(-T)/mu; x=X/-T; aT=aX=0.; i=0
    for m in range(-Kt,Kt+1):
        c=np.cos(m*s) if m>=0 else np.sin(-m*s)
        for k in range(2*Kx+2):
            v=z[i]*x**k*c; i+=1
            if k%2: aX+=v
            else: aT+=v
    return (-T)**n*aT,(-T)**n*aX
R=lambda T,X: X*np.exp(float(lg(np.array([-np.log(-T)/mu]),np.array([X/-T]))[0]))
from scipy.integrate import solve_ivp
worst=-9; slow=9; nan=0; tot=0
for _ in range(25):
    x0=r.uniform(.05,.9); w=np.exp(r.normal()*1.5); T0=-np.exp(-mu*r.uniform(0,2*np.pi)); X0=-T0*x0; a=1/(2*R(T0,X0)); pu,pv=a*w,a/w      # L=1, p_u=(p_T-p_X)/2
    V=lambda T,X:1/R(T,X)**2
    def f(t,y):
        T,X,pT,pX=y; h=1e-4*-T; return [pT,-pX,-(V(T+h,X)-V(T-h,X))/4/h*-1,-(V(T,X+h)-V(T,X-h))/4/h*-1]     # H=(pT^2-pX^2-V)/2: T'=pT, X'=-pX, pT'=V_T/2, pX'=V_X/2
    ev1=lambda t,y:y[1]+y[0]+1e-6; ev1.terminal=True; ev2=lambda t,y:-y[0]-.02; ev2.terminal=True
    S=solve_ivp(f,(0,50),[T0,X0,pu+pv,pv-pu],rtol=1e-8,atol=1e-10,events=[ev1,ev2]); Y=S.y[:,(S.y[1]<-S.y[0]*(1-2e-4))]
    H=[(pT*pT-pX*pX-V(T,X)) for T,X,pT,pX in Y.T]; assert max(map(abs,H))<1e-3*max(Y[2]**2),max(map(abs,H))
    L=np.array([ (lambda A:A[0]*pT+A[1]*pX)(fld(T,X)) for T,X,pT,pX in Y.T]); s=-np.log(-Y[0]); assert L.min()>0; d=np.diff(np.log(L))+gf*np.diff(s); nan+=int(np.isnan(d).any()); tot+=len(d); worst=max(worst,np.nanmax(d)); slow=min(slow,-(np.log(L[-1])-np.log(L[0]))/(s[-1]-s[0]))
print('steps %d, geodesics with NaN %d, slowest mean decay rate of l %.3f'%(tot,nan,slow)); assert nan==0
print('25 geodesics: max increase of log l + g s per step %.1e'%worst); assert worst<1e-4
k_=.38614472517; 
for k in (1,2,3,4): p=(k-.5)*(1-n+gf); print('k',k,'smallest degree p %.3f, largest rate lambda %.3f (sharp value for k: %.3f)'%(p,1-(1-k_)*p,k_-(k-1.5)*(1-k_)))
