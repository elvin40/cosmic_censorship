"""Evolution of the plane-wave state in the cone coordinate theta/R, with the twist density multiplied by (1+delta).
Exact solution for delta=0: state at the center constant, F=N^4*Kretschmann=0. Text output only; each run takes seconds."""
import numpy as np, sympy as sp, sys
import curvature as C
Fc=sp.lambdify((C.zP,C.zQ,C.JP,C.JQ,C.sw)+C.dz,C.F,'numpy')
c,om=1.,.05
def init(e):
    d=(c-4*e*om**2)*(c+4*e*om**2); q=1+4*e*e*om*om
    return (2*(c*c+16*e*e*om**4)/d/q,-4*e*om*(c*c-4*om*om)/d/q,16*c*e*om*om/d/q,-4*c*om*(4*e*e*om*om-1)/d/q,16*om*om*q/d)
def run(dl,n=801,ymax=6.,TM=10.):
    y=np.linspace(-ymax,ymax,n); h=y[1]-y[0]; m=n//2
    def dy(f):
        g=np.empty_like(f); g[2:-2]=(8*(f[3:-1]-f[1:-3])-(f[4:]-f[:-4]))/(12*h)
        for i in(0,1): g[i]=(-25*f[i]+48*f[i+1]-36*f[i+2]+16*f[i+3]-3*f[i+4])/(12*h)
        for i in(-1,-2): g[i]=(25*f[i]-48*f[i-1]+36*f[i-2]-16*f[i-3]+3*f[i-4])/(12*h)
        return g
    zP,zQ,JP,JQ,w=init(y)
    # sqrt(alpha)=N s/R at R=1, s^2=1-gyR^2/gRR, N^2=-R^2/gRR
    gRR=(-c*c+16*om**4*y*y)/4; gyR=-2*om*om*y; sa=np.sqrt(1/-gRR*(1-gyR**2/gRR))
    def f(s):
        zP,zQ,JP,JQ,la,lw=s; w=np.exp(lw); Y=lambda g:np.exp(la/2)*dy(g); x=zP-1; e=zP**2+zQ**2+JP**2+JQ**2
        r=np.array([-Y(JP)+w/2*zP-zQ**2+JQ**2,-Y(JQ)+w/2*zQ+x*zQ-JP*JQ,(-1+w/2)*JP-Y(zP),(-1+w/2)*JQ-Y(zQ)-x*JQ+JP*zQ,w,2-e/2+w/2])
        return r-y*np.array([dy(g) for g in s])
    s=np.array([zP,zQ,JP,JQ,2*np.log(sa),np.log(w*(1+dl))]); 
    con=np.exp(s[4]/2)*dy(s[5])-(zP*JP+zQ*JQ); print(f'delta={dl}: initial constraint defect {abs(con).max():.1e}, sqrt(alpha) at edge {sa[-1]:.2f} < ymax {ymax}')
    t=0.; lN=0.; dt=.2*h/ymax; ns=int(round(1/dt)); dt=1/ns; k=0
    def rep():
        Y=lambda g:(np.exp(s[4]/2)*dy(g))[m]; zP,zQ,JP,JQ=s[:4,m]; w=np.exp(s[5,m]); F=Fc(zP,zQ,JP,JQ,np.sqrt(w),*[Y(s[i]) for i in(0,1,2,3)])
        print(f'  tau={t:4.1f} zeta={zP-2:+.5f} w={w:.5f} J_Q={JQ:+.5f} 4w-Yz_Q^2={4*w-Y(s[1])**2:+.2e} F={F:+.3e} F/N^4={F*np.exp(-4*lN):+.3e} 0.5*ln(alpha)={s[4,m]/2:.3f}')
    rep()
    while k<TM*ns:
        rate=lambda s:-(((s[0,m]-1)**2+s[1,m]**2+s[2,m]**2+s[3,m]**2+3-np.exp(s[5,m]))/4)
        k1=f(s);k2=f(s+dt/2*k1);k3=f(s+dt/2*k2);k4=f(s+dt*k3); a=rate(s); s=s+dt/6*(k1+2*k2+2*k3+k4); lN+=dt/2*(a+rate(s)); t+=dt;k+=1
        if k%ns==0: rep()
for d in(0.,1e-3,-1e-3,1e-2,1e-1): run(d)
