"""Fourth-order part of kappa - DK_ray[H]: 2 s^4 <A4>, <A4> = 2 int_0^1 (1-r) Z1 Z3 dr/r. Minimize <A4>/K2^2 over profiles; also K4 = <A4> + var(A2)/2 as a check (h=v: K2=1/24, K4=13/4320)."""
import numpy as np,sys
from scipy.optimize import minimize
def setup(n):
    x=np.linspace(0,1,n+1);d=1/n;return x,d
def val(h,x,d):
    n=len(x)-1;c=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])*d/2)]
    H=c(h);H2=c(h*h);L=x[None]-x[:,None];np.fill_diagonal(L,1);m=(H[None]-H[:,None])/L;q=np.maximum(((H2[None]-H2[:,None])/L-m*m),0)/L  # var*(w-u)/(w-u)^2
    q=np.triu(q,1);m=np.triu(m,1);idx=np.arange(n+1)
    # psi3(D)= int_0^D du int_D^1 dw q (h(D)-m), D=1-r ; double cumulative sums
    def rect(F): # int over [0,D]x[D,1]
        G=(F[1:,1:]+F[:-1,1:]+F[1:,:-1]+F[:-1,:-1])*d*d/4;G=np.triu(G,0)
        S=np.zeros((n+1,n+1));S[1:,1:]=np.cumsum(np.cumsum(G,0),1);return S[idx,n]-S[idx,idx]
    p=h*rect(q)-rect(q*m);p=p[::-1];r=x                       # as function of r
    h1=h[::-1];P1=c(h1);Z1=h1-np.r_[h1[0],P1[1:]/r[1:]]
    p3=np.gradient(p,d,edge_order=2);Z3=np.zeros(n+1);Z3[1:]=p3[1:]-p[1:]/r[1:]
    f=np.zeros(n+1);f[1:]=(1-r[1:])*Z1[1:]*Z3[1:]/r[1:];g=np.zeros(n+1);g[1:]=Z1[1:]**2/r[1:];A2=c(g)
    K2=c(A2)[-1];return 2*c(f)[-1],K2,c(A2*A2)[-1]/2-K2*K2/2
def basis(b,x):
    if b=='cos': return np.array([np.cos(np.pi*k*x) for k in range(1,11)]).T
    if b=='log1': return np.array([np.exp(-((np.log(1-x+2e-2)+a)/.6)**2) for a in np.linspace(0,3.9,10)]).T
    if b=='log0': return np.array([np.exp(-((np.log(x+2e-2)+a)/.6)**2) for a in np.linspace(0,3.9,10)]).T
    if b=='bump': return np.array([np.exp(-((x-a)/.07)**2) for a in np.linspace(.05,.95,10)]).T
if __name__=='__main__':
    for n in (200,400): x,d=setup(n);a=val(x,x,d);print('h=v n',n,'K2',a[1]*24,'K4/(13/4320)',(a[0]+a[2])*4320/13)
    x,d=setup(200);xf,df=setup(800);xg,dg=setup(1600);rng=np.random.default_rng(0)
    for b in ('cos','log1','log0','bump'):
        B=basis(b,x);Bf=basis(b,xf);best=[]
        for t in range(3):
            f=lambda c:(lambda a:a[0]/a[1]**2)(val(B@c,x,d));c=rng.normal(size=10)
            for _ in range(3): c=minimize(f,c/np.linalg.norm(c),method='BFGS',options=dict(maxiter=150)).x
            a=val(Bf@c,xf,df);ax=val(basis(b,xg)@c,xg,dg);best.append((ax[0]/ax[1]**2,a[0]/a[1]**2,f(c),(a[0]+a[2])/a[1]**2))
        best.sort();print(b,'min <A4>/K2^2 at n=1600:',[round(q[0],4) for q in best],'n=800, 200, K4: ',np.round(best[0][1:],4),flush=True)
