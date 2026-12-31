"""G(p,S) = sup of q_top - p(q_bottom - lambda_bottom) over one ray, lambda_top=1, log radius range <= S (RANGE.md Section 3.3).
State om=sqrt(q/lam), x=1/(1-2m/r)=kappa/lam. v(S,om,x): value/lam going down. NUMERICAL (semi-Lagrangian)."""
import numpy as np,numba as nb,sys
@nb.njit(cache=True,parallel=False)
def solve(p,Smax,nw,nx,dt,wm,xm,zm,nz):
    W=np.linspace(0,wm,nw);Y=np.linspace(0,1,nx);X=1+(xm-1)*Y**2;v=np.zeros((nw,nx))
    for i in range(nw):
        for j in range(nx): v[i,j]=-p*(W[i]**2-1)
    t0=v.copy();nt=int(round(Smax/dt));out=np.zeros(nt+1);arg=np.zeros((nt+1,2))
    for n in range(nt+1):
        b=-1e9
        for i in range(nw):
            for j in range(nx):
                g=W[i]**2+v[i,j]
                if g>b: b=g;arg[n,0]=W[i];arg[n,1]=X[j]
        out[n]=b
        u=np.empty_like(v)
        for i in range(nw):
            for j in range(nx):
                x=X[j];best=t0[i,j]
                for k in range(nz):
                    z=zm*(k/(nz-1))**2
                    xn=x*np.exp((x-1-z*z)*dt)
                    if xn<1:
                        # z limited by x>=1
                        z=np.sqrt(x-1+np.log(x)/dt);xn=1.
                    if xn>xm: continue
                    om=abs(W[i]*np.exp((z*z+x-1)*dt/2)-z/np.sqrt((x+xn)/2)*dt)
                    if om>=wm: continue
                    a=om/wm*(nw-1);ia=int(a);fa=a-ia;c=np.sqrt((xn-1)/(xm-1))*(nx-1);ic=min(int(c),nx-2);fc=c-ic
                    val=((1-fa)*((1-fc)*v[ia,ic]+fc*v[ia,ic+1])+fa*((1-fc)*v[ia+1,ic]+fc*v[ia+1,ic+1]))*np.exp(-((x+xn)/2-1)*dt)
                    if val>best: best=val
                u[i,j]=best
        v=u
    return out,arg
if __name__=='__main__':
    for p in (.3,.6,1.,1.5,2.5):
        for g in ((121,61,.05,40),(241,121,.025,80)):
            o,a=solve(p,3.,g[0],g[1],g[2],5.,8.,6.,g[3]);k=int(round(.5/g[2]));print(p,g,'S=0,.5,..3:',np.round(o[::k],3),'arg',np.round(a[-1],2),flush=True)
