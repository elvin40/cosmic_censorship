"""(1) model + shift field: homogeneous ODE monodromy with chi_tt=x2/|x|^5. (2) center limit V/r^3 -> (phi' dphi'-phi'' dphi)/3. (3) static two-stream flow at high frequency. (4) bound for theta_0 for random zero-mean cone data."""
from model import *
c,H,sol=orbit(1.4)
def f(T,y):   # y=(x1,x2,p1,p2,chi,q): x=e^{-T/2}y, p=K y, chi_T=q, chi_TT=-q+f
    x1,x2,p1,p2,k,q=y; R=x1*x1+x2*x2; return [p1+x1/2,p2+x2/2,-p1/2+U0*(R**-1.5-3*x1*x1*R**-2.5),-p2/2-3*U0*x1*x2*R**-2.5,q,-q+x2*R**-2.5]
def flow(y): return solve_ivp(f,[0,H],y,rtol=1e-12,atol=1e-13,method='DOP853').y[:,-1]*np.array([1,-1,1,-1,-1,-1])
th,ths=sol(0); a=np.sqrt(2*c); x=np.array([a*np.cos(th),a*np.sin(th)]); xT=np.array([0.,a*ths/(2*c)]) if abs(th)<1e-9 else None
b=np.concatenate([x,xT-x/2]); 
from scipy.optimize import fsolve
g=lambda z:flow(np.concatenate([b,z]))[4:]-z; z=fsolve(g,[0,0]); y0=np.concatenate([b,z]); print('periodicity error of the alternating solution with chi:',abs(flow(y0)-y0).max(),'chi amplitude scale',z)
J=np.array([(flow(y0+1e-7*e)-flow(y0-1e-7*e))/2e-7 for e in np.eye(6)]).T; w=np.linalg.eigvals(J); print('multipliers (reflection included)',np.round(w,4),'e^H=%.3f'%np.exp(H),'rates',np.round(np.log(abs(w))/H,4))
from common import *
B,S=bgrun(TAGS[0],128,Tend=6.); C,h,R,u,t=state(B,S,4.3,64); o=C.o; D=(np.cos(3*o.x)+o.x**2)[:,None]; out=march(C,h,R,u,4.4,D=D,store=1,trim=False,cf=4.)[1]; i=len(out)//2; W=out[i-4:i+5]; us=np.array([s[0] for s in W])-W[4][0]
P1=np.polyfit(us/us[-1],[s[2][0] for s in W],6)[::-1]; P2=np.polyfit(us/us[-1],[s[3][0,0] for s in W],6)[::-1]; k=1/us[-1]; pr=(P1[1]*k*P2[1]*k-2*P1[2]*k*k*P2[0])/3
s=W[4]; V=Vof(o,s[2],s[1],s[3])[:,0]; m=(o.x>.002)&(o.x<.05); print('V/r^3 for r/R in (0.002,0.05):',np.round(V[m]/(o.x[m]*s[1])**3,0),'linear extrapolation to r=0: %.0f'%np.polyfit(o.x[m],V[m]/(o.x[m]*s[1])**3,1)[-1],'predicted %.0f'%pr)
print('static two-stream flow: L=ln(r/P), 2 L y, integral of a, needed gain L')
for y00 in (.3,3.):
    q=solve_ivp(lambda l,y:[-y[0]*(y[1]+y[0])/(1-y[1]),y[0]-y[1],y[1]/(1-y[1])],[0,1000],[y00,0,0],rtol=1e-10,atol=1e-12,dense_output=True).sol
    print(' y0',y00,[(L,round(2*L*q(L)[0],3),round(q(L)[2],2)) for L in (3,10,30,100,1000)])
rng=np.random.default_rng(1); worst=0
for _ in range(60):
    Pp=10**rng.uniform(-1,.7); n=128; t=np.arange(n)*Pp/n; am=rng.uniform(.05,.7); z=sum(rng.normal()*np.cos(2*np.pi*j*t/Pp+rng.uniform(0,6.3))/j for j in (1,2,3)); z*=am/np.sqrt((z*z).mean())
    # kappa'=kappa(kappa-1-z^2): 1/kappa=v, v'=(1+z^2)v-1 -> periodic; theta'=a theta+z periodic (solve backward)
    F=lambda T,y:[(1+np.interp(T%Pp,np.r_[t,Pp],np.r_[z,z[0]])**2)*y[0]-1,(1/y[0]-1)*y[1]+np.interp(T%Pp,np.r_[t,Pp],np.r_[z,z[0]])]
    y=[.8,0.]; y=solve_ivp(F,[0,-np.ceil(18/Pp)*Pp],y,rtol=1e-6,atol=1e-9).y[:,-1]
    v0=y[0]
    A=solve_ivp(F,[0,-Pp],[v0,0.],rtol=1e-8,atol=1e-11).y[1,-1]; A1=solve_ivp(F,[0,-Pp],[v0,1.],rtol=1e-8,atol=1e-11).y[1,-1]; th0=A/(1-(A1-A)); s=solve_ivp(F,[0,-Pp],[v0,th0],rtol=1e-8,atol=1e-11,max_step=Pp/60); a=(z*z).mean(); worst=max(worst,abs(s.y[1]).max()/(np.exp(a*Pp)*Pp*np.sqrt(a)))
print('largest |theta_0|/(e^{<a>P} P sqrt<a>) over 60 random zero-mean cone data: %.3f (bound: 1)'%worst)
