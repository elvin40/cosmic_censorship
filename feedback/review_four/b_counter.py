"""ATOMS 3.2 with s4 (fourth order, smooth map in v) at three resolutions, and K_y(0,V) by adaptive quadrature."""
from s4 import *;from scipy.integrate import solve_ivp
d,rho=1e-8,.005;phi=lambda r:.5*np.log((r*r+d*d)/(r*r+rho*rho))/np.log(d/rho)*0+.5*np.log((r*r+1e-16)/(r*r+2.5e-5))
hl=lambda r:phi(r)+r*r*(1/(r*r+1e-16)-1/(r*r+2.5e-5));bump=lambda v:np.exp(-((v-1)/.05)**2);V=1.3
D=[(.3816,.56),(.3384,.84),(.36,.70)]
def mesh(N):
    # x -> v: logarithmic near 0, extra density at v=1
    a=1e-9;den=lambda v:1/(v+a)/np.log(V/a)*1.0+1.2/np.sqrt((v-1)**2+.08**2)/2/np.arcsinh(1/.08);t=np.r_[0,np.geomspace(1e-12,V,400001)]
    from scipy.interpolate import CubicSpline as CS
    F=np.r_[0,np.log((t[1:]+a)/a)]/np.log(V/a)+.6/np.arcsinh(1/.08)*(np.arcsinh((t-1)/.08)-np.arcsinh(-1/.08));T=F[-1];x=np.linspace(0,T,N);lo=np.zeros(N);hi=np.full(N,V);G=lambda v:np.log((v+a)/a)/np.log(V/a)+.6/np.arcsinh(1/.08)*(np.arcsinh((v-1)/.08)-np.arcsinh(-1/.08))
    lo=np.full(N,np.log(1e-14));hi=np.full(N,np.log(V))
    for _ in range(200): m=(lo+hi)/2;k=G(np.exp(m))<x;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    v=np.exp(hi);v[0]=0;v[-1]=V;return v,T/(N-1)/(1/(v+a)/np.log(V/a)+.6/np.arcsinh(1/.08)/np.sqrt((v-1)**2+.08**2))
def Ky0(x,z):
    h=lambda r:x*hl(r)+z*bump(r)
    # ODE in u=log r: (r phi)'=h r ; L'=theta^2 ; (r gbar)'=g r
    def f(u,y): r=np.exp(u);t=h(r)-y[0]/r;return [h(r)*r,t*t,np.expm1(y[1])*r]
    r0=1e-11;s=solve_ivp(f,(np.log(r0),np.log(V)),[h(0)*r0,0,0],method='DOP853',rtol=1e-10,atol=1e-14,max_step=.05);y=s.y[:,-1];return (np.expm1(y[1])-y[2]/V)/V
k=[Ky0(*q) for q in D];print('first cone K_y(0,V):',k,'(sum-2mid)/mid = %.5f'%((k[0]+k[1]-2*k[2])/k[2]))
for N in (601,1201,2401):
    v,vp=mesh(N);Q=[run(v,vp,(x*hl(v)+z*bump(v))[None]) for x,z in D];print('N',N,'all arrive',[q[3]==-1 for q in Q],'Kc max',[round(float(np.nanmax(q[2])),4) for q in Q])
    for y in (1e-8,1e-7,1e-6,1e-3):
        # interpolate in y on the ray V
        i=np.arange(0,N,2);K=[np.interp(np.log(y),np.log(v[i][1:]),q[0][1:,0,-1]) for q in Q];S=[np.interp(np.log(y),np.log(v[i][1:]),q[1][1:,0,-1]) for q in Q]
        sd=lambda a:(a[0]+a[1]-2*a[2])/a[2];print('   y %.0e K_m %.4e  K: %.5f  S: %.5f  sqrt S: %.5f'%(y,K[2],sd(K),sd(S),sd(np.sqrt(S))))
    a=[q[2][0,-1] for q in Q];print('   arrival K: %.4f  sqrt(1-lam) %.4f'%((a[0]+a[1]-2*a[2])/a[2],(lambda b:(b[0]+b[1]-2*b[2])/b[2])(np.sqrt(-np.expm1(-np.array(a))))),flush=True)
