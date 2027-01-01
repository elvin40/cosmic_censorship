"""Nonlinear test of Theorem 2: smooth twisted data on T^3, with and without the perturbation dz = eps*exp(ik theta)/(ik) (J unchanged).
Transported fields L+-: D+- L+- = w-3/2 (so |Gamma+-|=exp L+-), and I+-: D+- I+- = |x-+J|^2+w.
Compared: |Y dZ+-| with eps*Gamma+-, and the maximum of |F| in windows of two local periods with 4 eps^2 Gamma+Gamma-."""
import sys, io, contextlib, numpy as np
sys.path.insert(0,'../t2_twist_2')
import sympy as sp
with contextlib.redirect_stdout(io.StringIO()): import curvature as C
Fc=sp.lambdify((C.zP,C.zQ,C.JP,C.JQ,C.sw)+C.dz,C.F,'numpy'); TM=3.; eps=.5

def run(k,N,eps,K=.5):
    x=2*np.pi*np.arange(N)/N; h=2*np.pi/N
    dx=lambda f:(45*(np.roll(f,-1,-1)-np.roll(f,1,-1))-9*(np.roll(f,-2,-1)-np.roll(f,2,-1))+np.roll(f,-3,-1)-np.roll(f,3,-1))/(60*h)
    U=.2*np.cos(x); A=.2*np.sin(x); JP=-.4*np.sin(x); JQ=np.exp(2*U)*.2*np.cos(x); zP=1.2+.3*np.cos(x); zQ=.2*np.cos(x)
    if eps: zP=zP+eps*np.sin(k*x)/k; zQ=zQ-eps*np.cos(k*x)/k
    t=-(zP*JP+zQ*JQ).mean()/max(1e-30,(JP**2+JQ**2).mean()); zP=zP+t*JP; zQ=zQ+t*JQ
    G=np.fft.rfft(zP*JP+zQ*JQ); m=np.arange(len(G)); G[0]=0; G[1:]/=1j*m[1:]; lw=np.fft.irfft(G,N)+2*np.log(K)
    y=np.array([zP,zQ,JP,JQ,0*x,lw,0*x,0*x,0*x,0*x,-JP*0])
    def f(t,y):
        zP,zQ,JP,JQ,la,lw=y[:6]; w=np.exp(lw); s=np.exp(-t+la/2); D=s*dx(y); X=zP-1; e=zP**2+zQ**2+JP**2+JQ**2; kap=(X**2+zQ**2+JP**2+JQ**2+w+3)/4
        return np.array([-D[2]+w/2*zP-zQ**2+JQ**2,-D[3]+w/2*zQ+X*zQ-JP*JQ,(-1+w/2)*JP-D[0],(-1+w/2)*JQ-D[1]-X*JQ+JP*zQ,w,2-e/2+w/2,
            -D[6]+w-1.5,D[7]+w-1.5,-D[8]+(X-JP)**2+(zQ-JQ)**2+w,D[9]+(X+JP)**2+(zQ+JQ)**2+w,w/2-kap])
    t=0.; out=[]; nxt=1.
    while t<TM-1e-12:
        dt=min(.5*h/np.exp(-t+y[4]/2).max(),.01,nxt-t); k1=f(t,y);k2=f(t+dt/2,y+dt/2*k1);k3=f(t+dt/2,y+dt/2*k2);k4=f(t+dt,y+dt*k3); y=y+dt/6*(k1+2*k2+2*k3+k4); t+=dt
        if abs(t-nxt)<1e-12: nxt+=1; s=np.exp(-t+y[4]/2); D=s*dx(y); out.append((t,y.copy(),D,Fc(*y[:4],np.exp(y[5]/2),*D[:4])))
    return out
for k,N in((32,2048),(128,8192)):
    b=run(k,N,0.); p=run(k,N,eps)
    for (t,y,D,F),(_,yp,Dp,Fp) in zip(b,p):
        d=Dp-D; a=np.hypot(d[0]+d[2],d[1]+d[3]); c=np.hypot(d[0]-d[2],d[1]-d[3]); q=lambda r:np.round(np.quantile(r,[.05,.5,.95]),3)
        W=max(1,int(round(2*N/k*.5))); M=np.max([np.roll(abs(Fp),j) for j in range(-W,W+1,max(1,W//32))],0); pred=4*eps**2*np.exp(y[6]+y[7]); 
        print(f'k={k} tau={t:.0f} |YdZ+|/(eps G+) 5,50,95%:{q(a/(eps*np.exp(y[6])))} same for -:{q(c/(eps*np.exp(y[7])))} window max|F|/pred:{q(M/pred)} min {np.min(M/pred):.2f}; background max|F|/pred median {np.median(abs(F)/pred):.2f}; I+,I- min {y[8].min():.2f} {y[9].min():.2f}; sup|dstate| {abs((yp-y)[:4]).max():.4f}',flush=True)
