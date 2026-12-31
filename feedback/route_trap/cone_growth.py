# Exterior of a self-similar singular cone (a = mu/(1-mu) = a0 on the cone), spherical Einstein-scalar field.
# sigma = log(r/r0(t)), r0 = e^-t. Perturbation of theta at t=0: eps*sigma^alpha. Expected linear rate: a0 - alpha(1-a0).
# theta_t = (a theta + zeta)N - (1-N) theta_sigma ; a' = (1+a)(theta^2-a), N' = (a-1)N, zeta' = -theta - a zeta (prime = d/dsigma)
import numpy as np, sys
SMAX=0.05  # the background itself traps near sigma=0.13, so stay well inside
a0=0.65; k=np.sqrt(a0); th0=-1/k; z0=k           # zeta0^2=a0, a0 th0+zeta0=0
n=2400; ymin=np.log(SMAX)-14; y=np.linspace(ymin,np.log(SMAX),n); s=np.exp(y); h=y[1]-y[0]
a1=(1+a0)*(th0**2-a0); th1=(a1*th0-th0-a0*z0)/(1-2*a0)
def sweep(th):
    a=np.empty(n); N=np.empty(n); z=np.empty(n)
    A=a0+a1*s[0]; M=1+(a0-1)*s[0]; Z=z0+(-th0-a0*z0)*s[0]; a[0],N[0],z[0]=A,M,Z
    for i in range(n-1):
        ds=s[i+1]-s[i]
        f=lambda A,M,Z,T:((1+A)*(T*T-A),(A-1)*M,-T-A*Z)
        p=f(A,M,Z,th[i]); q=f(A+ds*p[0],M+ds*p[1],Z+ds*p[2],th[i+1])
        A+=ds*(p[0]+q[0])/2; M+=ds*(p[1]+q[1])/2; Z+=ds*(p[2]+q[2])/2
        if A>200: return a,N,z,i          # mu > 0.995: trapped sphere about to form
        a[i+1],N[i+1],z[i+1]=A,M,Z
    return a,N,z,None
try:
    from numba import njit
    @njit
    def core(th,s,a0,a1,th0,z0):
        n=len(s);a=np.empty(n);N=np.empty(n);z=np.empty(n)
        A=a0+a1*s[0];M=1+(a0-1)*s[0];Z=z0+(-th0-a0*z0)*s[0];a[0]=A;N[0]=M;z[0]=Z
        for i in range(n-1):
            d=s[i+1]-s[i];T=th[i];U=th[i+1]
            p0=(1+A)*(T*T-A);p1=(A-1)*M;p2=-T-A*Z
            B=A+d*p0;C=M+d*p1;D=Z+d*p2
            A+=d*(p0+(1+B)*(U*U-B))/2;M+=d*(p1+(B-1)*C)/2;Z+=d*(p2-U-B*D)/2
            if not A<200: return a,N,z,i
            a[i+1]=A;N[i+1]=M;z[i+1]=Z
        return a,N,z,-1
    def sweep(th):
        r=core(th,s,a0,a1,th0,z0); return r[0],r[1],r[2],(None if r[3]<0 else r[3])
except ImportError: pass
# background: relax the self-similar ODE (1-N)theta' = (a theta+zeta)N from sigma=0 with coefficient th1
def background():
    th=np.empty(n); T=th0+th1*s[0]; X=np.array([T,a0+a1*s[0],1+(a0-1)*s[0],z0-(th0+a0*z0)*s[0]]); th[0]=T
    def F(yy,X):
        T,A,M,Z=X; e=np.exp(yy); return np.array([e*(A*T+Z)*M/(1-M),e*(1+A)*(T*T-A),e*(A-1)*M,-e*(T+A*Z)])
    for i in range(n-1):
        k1=F(y[i],X);k2=F(y[i]+h/2,X+h/2*k1);k3=F(y[i]+h/2,X+h/2*k2);k4=F(y[i]+h,X+h*k3)
        X=X+h/6*(k1+2*k2+2*k3+k4); th[i+1]=X[0]
    return th
bg=background()
def rhs(th):
    a,N,z,hit=sweep(th)
    if hit is not None: return None,a,hit
    d=np.empty(n); d[2:-1]=(2*th[3:]+3*th[2:-1]-6*th[1:-2]+th[:-3])/(6*h)
    d[-1]=(3*th[-1]-4*th[-2]+th[-3])/(2*h); d[0]=0; d[1]=(th[2]-th[0])/(2*h)
    return (a*th+z)*N-(1-N)/s*d,a,None
RB=rhs(bg)[0]                                      # discretization residual of the background, subtracted (well-balanced)
def run(eps,alpha,T=70.,dt=.004):
    lam=a0-alpha*(1-a0); f=eps*s**alpha; th=bg+f; t=0; out=[]
    j=np.argmin(abs(s-1e-4))
    while t<T:
        ks=[]
        for c in (0,.5,.5,1):
            r,a,hit=rhs(th+c*dt*(ks[-1] if ks else 0))
            if r is None: return ('trapped',round(t,2),round(float(s[hit]),4),out)
            r=r-RB; r[0]=lam*eps*s[0]**alpha*np.exp(lam*(t+c*dt)); ks.append(r)
        th=th+dt/6*(ks[0]+2*ks[1]+2*ks[2]+ks[3]); t+=dt
        if abs(t/4-round(t/4))<dt/8 : out.append((round(t),(th[j]-bg[j])))
    return ('no trapped sphere up to t=%g'%T,round(float(a.max()),3),None,out)
if __name__=='__main__':
    print('a0',a0,'threshold exponent',a0/(1-a0),'max a of background',rhs(bg)[1].max())
    for alpha in (0.5,1.1,1.5,2.2,3.0):
        for eps in (1.,-1.):
            r=run(eps,alpha); o=r[3]
            rate=np.log(abs(o[2][1]/o[0][1]))/(o[2][0]-o[0][0]) if len(o)>2 and o[0][1]!=0 else None
            print('alpha',alpha,'eps',eps,'linear rate expected %.4f'%(a0-alpha*(1-a0)),'measured',rate,'->',r[:3],flush=True)
