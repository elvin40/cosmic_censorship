"""Test of Theorem 2 close to the flat state: background z=(2,0), J=0, w=1e-6 at tau=0, no theta-dependence. Same perturbation as waves.py.
The perturbed solution then depends on (tau,k theta) only, so one period of theta is enough. The maximum of |F| and of |K|=|F|/N^4 is taken over
space-time windows: one spatial period and one period pi/(k R sqrt(alpha)) of the relative phase in tau."""
import sys, io, contextlib, numpy as np, sympy as sp
sys.path.insert(0,'../t2_twist_2')
with contextlib.redirect_stdout(io.StringIO()): import curvature as C
Fc=sp.lambdify((C.zP,C.zQ,C.JP,C.JQ,C.sw)+C.dz,C.F,'numpy'); n=48; eps=.5; TM=6
def run(k,eps):
    x=2*np.pi*np.arange(n)/n/k; m=1j*k*np.fft.rfftfreq(n,1/n); dx=lambda f:np.fft.irfft(m*np.fft.rfft(f),n)
    y=np.array([2+eps*np.sin(k*x)/k,-eps*np.cos(k*x)/k,0*x,0*x,0*x,0*x+np.log(1e-6),0*x])
    def f(t,y):
        zP,zQ,JP,JQ,la,lw,_=y; w=np.exp(lw); s=np.exp(-t+la/2); D=s*dx(y[:4]); X=zP-1; e=zP**2+zQ**2+JP**2+JQ**2; kap=(X**2+zQ**2+JP**2+JQ**2+w+3)/4
        return np.array([-D[2]+w/2*zP-zQ**2+JQ**2,-D[3]+w/2*zQ+X*zQ-JP*JQ,(-1+w/2)*JP-D[0],(-1+w/2)*JQ-D[1]-X*JQ+JP*zQ,w,2-e/2+w/2,w/2-kap])
    t=0.; res=[]
    while t<TM:
        dt=min(1.5/(k*n/2)*np.exp(t),.01); k1=f(t,y);k2=f(t+dt/2,y+dt/2*k1);k3=f(t+dt/2,y+dt/2*k2);k4=f(t+dt,y+dt*k3); y=y+dt/6*(k1+2*k2+2*k3+k4); t+=dt
        s=np.exp(-t+y[4]/2); F=Fc(*y[:4],np.exp(y[5]/2),*(s*dx(y[:4]))); res.append((t,abs(F).max(),abs(F/np.exp(4*y[6])).max()))
    return np.array(res)
for k in(1000,10000):
    r=run(k,eps); b=run(k,0.)
    for T in range(1,TM+1):
        per=np.pi/k*np.exp(T); i=(r[:,0]<=T)&(r[:,0]>T-max(per,.011)); j=(b[:,0]<=T)&(b[:,0]>T-.011)
        print(f'k={k} tau={T} max|F|/(4 eps^2 Gamma+Gamma-)={r[i,1].max()/(4*eps**2*np.exp(-3*T)):.3f} max|K|={r[i,2].max():.3e} predicted 4eps^2 e^tau={4*eps**2*np.exp(T):.3e} background |K|={b[j,2].max():.2e}',flush=True)
