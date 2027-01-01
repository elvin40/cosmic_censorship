"""Test of I0 = zeta^2 + w + b^2/4 at an angle where z_Q=0, state near z=(2,0) (flat Kasner). Local grid |x|<=L, x scaled out:
solve in y = theta/R (cone coordinate), alpha(0)-normalized; fields odd/even about y=0; grid covers the domain of dependence."""
import numpy as np
def run(b0,w0,ze0,TM=12.,n=241,ymax=3.):
    y=np.linspace(-ymax,ymax,n); h=y[1]-y[0]
    def dy(f):
        g=np.empty_like(f); g[2:-2]=(8*(f[3:-1]-f[1:-3])-(f[4:]-f[:-4]))/(12*h)
        for i in (0,1): g[i]=(-25*f[i]+48*f[i+1]-36*f[i+2]+16*f[i+3]-3*f[i+4])/(12*h)
        for i in (-1,-2): g[i]=(25*f[i]-48*f[i-1]+36*f[i-2]-16*f[i-3]+3*f[i-4])/(12*h)
        return g
    # y=theta/R: d/dtau|_theta = d/dtau|_y + y d/dy (outflow for ymax>sup sqrt(alpha)); Y = sqrt(alpha) d/dy
    def f(s):
        zP,zQ,JP,JQ,la,lw=s; w=np.exp(lw); Y=lambda g:np.exp(la/2)*dy(g); xP=zP-1; e=zP**2+zQ**2+JP**2+JQ**2
        r=np.array([-Y(JP)+w/2*zP-zQ**2+JQ**2,-Y(JQ)+w/2*zQ+xP*zQ-JP*JQ,(-1+w/2)*JP-Y(zP),(-1+w/2)*JQ-Y(zQ)-xP*JQ+JP*zQ,w,2-e/2+w/2])
        return r-y*np.array([dy(g) for g in s])
    s=np.array([2+ze0+0*y,b0*y,0*y,-b0/2+0*y,0*y,np.log(w0)+0*y]); t=0;dt=.25*h/ymax; m=n//2; rows=[]; k=0
    while t<TM:
        # remove the growing mode of z_Q at the center: the angle is the zero of z_Q (odd data keep it exactly zero)
        k1=f(s);k2=f(s+dt/2*k1);k3=f(s+dt/2*k2);k4=f(s+dt*k3); s=s+dt/6*(k1+2*k2+2*k3+k4); t+=dt; k+=1
        if k%int(1/dt)==0:
            b=np.exp(s[4,m]/2)*dy(s[1])[m]; ze=s[0,m]-2; w=np.exp(s[5,m]); rows.append((t,ze,w,b,s[3,m],ze**2+w+b*b/4))
    return rows
for p in [(.2,.01,-.05),(.1,.02,0.),(.3,1e-4,0.),(.05,.0025,-.1)]:
    print('b0,w0,zeta0 =',p)
    for r in run(*p): print('  t=%.1f zeta=%+.4f w=%.5f b=%+.4f J_Q=%+.4f I0=%.5f'%r)
