"""Nonlinear evolution (state equations of T2_TWIST.md Lemma 1, in theta/R^(1-w0/2)) of the plane-wave cone with small perturbations of the state.
Fit F(tau,0)=Re(A e^{mu tau}) and compare with mu=(1-q)/2 + 8 i omega (c=1)."""
import numpy as np, sys, io, contextlib
sys.path.insert(0,'../t2_twist_2')
import sympy as sp
with contextlib.redirect_stdout(io.StringIO()): import curvature as C
Fc=sp.lambdify((C.zP,C.zQ,C.JP,C.JQ,C.sw)+C.dz,C.F,'numpy')
def init(e,om,c=1.):
    d=(c-4*e*om**2)*(c+4*e*om**2); q=1+4*e*e*om*om
    return [2*(c*c+16*e*e*om**4)/d/q,-4*e*om*(c*c-4*om*om)/d/q,16*c*e*om*om/d/q,-4*c*om*(4*e*e*om*om-1)/d/q,16*om*om*q/d]
def run(om,pert,dl,n=801,TM=10.):
    q=np.sqrt(1-32*om**2); w0=16*om**2; ymax=1.5*4/(1+q)
    y=np.linspace(-ymax,ymax,n); h=y[1]-y[0]; m=n//2
    def dy(f):
        g=np.empty_like(f); g[...,2:-2]=(8*(f[...,3:-1]-f[...,1:-3])-(f[...,4:]-f[...,:-4]))/(12*h)
        for i in(0,1): g[...,i]=(-25*f[...,i]+48*f[...,i+1]-36*f[...,i+2]+16*f[...,i+3]-3*f[...,i+4])/(12*h)
        for i in(-1,-2): g[...,i]=(25*f[...,i]-48*f[...,i-1]+36*f[...,i-2]-16*f[...,i-3]+3*f[...,i-4])/(12*h)
        return g
    zP,zQ,JP,JQ,w=init(y,om); gRR=(-1+16*om**4*y*y)/4; gyR=-2*om*om*y; sa=np.sqrt(1/-gRR*(1-gyR**2/gRR)); lw=np.log(w)
    g=np.exp(-y**2)
    if pert=='w': lw=lw+np.log1p(dl)
    if pert=='zP' or pert=='JP':   # even zP (or odd JP) bump; ln w from the constraint Y ln w=z.J
        if pert=='zP': zP=zP+dl*g
        else: JP=JP+dl*y*g
        r=(zP*JP+zQ*JQ)/sa; I=np.concatenate([[0],np.cumsum((r[1:]+r[:-1])/2*h)])
        r0=(init(y,om)[0]*init(y,om)[2]+init(y,om)[1]*init(y,om)[3])/sa; I0=np.concatenate([[0],np.cumsum((r0[1:]+r0[:-1])/2*h)])
        lw=lw+(I-I[m])-(I0-I0[m])
    s=np.array([zP,zQ,JP,JQ,2*np.log(sa),lw])
    def f(s):
        zP,zQ,JP,JQ,la,lw=s; w=np.exp(lw); D=dy(s); a=np.exp(la/2); x=zP-1; e=zP**2+zQ**2+JP**2+JQ**2
        r=np.array([-a*D[2]+w/2*zP-zQ**2+JQ**2,-a*D[3]+w/2*zQ+x*zQ-JP*JQ,(-1+w/2)*JP-a*D[0],(-1+w/2)*JQ-a*D[1]-x*JQ+JP*zQ,w-w0,2-e/2+w/2]); return r-(1-w0/2)*y*D
    ns=int(np.ceil(ymax/(.25*h)))//10*10+10; dt=1/ns; out=[]; lN=0.
    def F():
        a=np.exp(s[4,m]/2); D=dy(s)[:,m]*a; return Fc(*s[:4,m],np.exp(s[5,m]/2),*D[:4])
    for k in range(int(TM*ns)+1):
        if k%(ns//10)==0: out.append((k*dt,F()))
        k1=f(s);k2=f(s+dt/2*k1);k3=f(s+dt/2*k2);k4=f(s+dt*k3); s=s+dt/6*(k1+2*k2+2*k3+k4)
        s[:,3:-3]+=.01*(s[:,:-6]-6*s[:,1:-5]+15*s[:,2:-4]-20*s[:,3:-3]+15*s[:,4:-2]-6*s[:,5:-1]+s[:,6:])
    return np.array(out).T
def prony(t,F):  # two-term recurrence F_{n+2}=a F_{n+1}+b F_n with lag 1
    L=10; A=np.c_[F[L:-L],F[:-2*L]]; a,b=np.linalg.lstsq(A,F[2*L:],rcond=None)[0]; r=np.roots([1,-a,-b]); return np.log(r.astype(complex))
for om in(.05,.1,.14,.16):
    q=np.sqrt(1-32*om**2); print(f'omega={om} q={q:.5f} predicted mu: {(1-q)/2:.5f} +- {8*om:.5f} i')
    base=run(om,'w',0.)
    for p,dl in(('w',1e-4),('zP',1e-4),('JP',1e-4)):
        t,F=run(om,p,dl); F=F-base[1]; i=t>=4
        mu=prony(t[i],F[i]); print(f'  perturbation of {p}, size {dl}: fitted mu {np.round(mu,5)}; F/delta at tau=0,3,6,9: {np.round(F[[0,30,60,90]]/dl,4)}',flush=True)
