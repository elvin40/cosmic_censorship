"""Regge-Wheeler l=2, M=1. (1) data with tail h~r^-s (Psi~r^{1-s}): decay rate at r=6, expected 2+s.
(2) smooth bump at r~rho only, amplitude rho^-s: (a) near-zone peak *rho^{2+s} bounded (b) size at t=4rho relative to peak."""
import numpy as np
h=0.1
def setup(T):
    x=np.arange(-T/2-60,T+400.,h); y=np.where(x>4,np.log(np.maximum(x,4.1)/2),(x-2)/2)
    for _ in range(80): y=y-(2+2*np.exp(y)+2*y-x)/(2*np.exp(y)+2)
    r=2+2*np.exp(y); return x,r,np.exp(y)/(1+np.exp(y))*(6/r**2-6/r**3)
def step(z):
    z=np.clip(z,1e-9,1-1e-9); a=np.exp(-1/z); return a/(a+np.exp(-1/(1-z)))
def run(p,q,x,V,i,T):
    dt=0.5*h; u0=p
    def L(u):
        w=-V*u; w[1:-1]+=(u[2:]-2*u[1:-1]+u[:-2])/h**2; return w
    u1=p+dt*q+dt*dt/2*L(p); out=[]
    for k in range(1,int(T/dt)):
        u0,u1=u1,2*u1-u0+dt*dt*L(u1)
        if k%100==0: out.append(((k+1)*dt,u1[i]))
    return np.array(out)
if __name__=="__main__":
    T=1500; x,r,V=setup(T); i=np.argmin(abs(r-6)); on=step((r-6)/6)
    for s in (1.,.75,.55):
        o=run(on*r**(1-s),on*r**-s,x,V,i,T); at=lambda t:abs(np.interp(t,o[:,0],o[:,1]))
        R=[np.log(at(a)/at(b))/np.log(b/a) for a,b in((600,800),(800,1100),(1100,1400))]
        print("tail s=%.2f rates"%s,np.round(R,3),"expected",2+s); assert abs(R[-1]-2-s)<.05
    s=.75
    for rho in (50,100,200,400):   # b: smooth bump at r~rho, z^8 at small z (negligible near the hole)
        T=8*rho+100; x,r,V=setup(T); i=np.argmin(abs(r-6)); z=r/rho; b=z**8*np.exp(-2*z*z)
        o=run(b*r**(1-s),b*r**-s,x,V,i,T); w=abs(o[:,1]); c=w.max()*rho**(2+s)
        print("bump rho",rho,"peak*rho^{2+s}=%.0f"%c,"t_peak/rho=%.2f"%(o[w.argmax(),0]/rho),"size at t=8rho / peak=%.1e"%(np.interp(8*rho,o[:,0],w)/w.max()),
          "size in weight r^{1.51}: %.1f x amplitude"%(rho**(1.51-s)))
