"""Exterior of a self-similar singular cone, characteristic form in (t,v). Tests Theorem 1 of WCC.md (mean square of the
difference of two exteriors is transported) and the trapping of random exterior data (Theorem 3).
N: a=a0, zeta=k=sqrt(a0), theta=-1/k. e=a0/(1-a0). Only sigma<=SM is used (the smooth background traps near sigma=0.13)."""
import numpy as np
from numba import njit
a0=.65;k=a0**.5;e=a0/(1-a0);SM=.05;n=1600
lv=np.linspace(-19,np.log(SM),n);v=np.exp(lv)
def bg():                                   # smooth self-similar exterior theta_K(sigma)
    th0=-1/k;a1=(1+a0)*(th0**2-a0);th1=(a1*th0-th0-a0*k)/(1-2*a0);y=np.log(np.log1p(v));s=np.exp(y[0])
    X=np.array([th0+th1*s,a0+a1*s,1+(a0-1)*s,k-(th0+a0*k)*s]);out=[X[0]]
    def F(y,X):
        T,A,M,Z=X;s=np.exp(y);return s*np.array([(A*T+Z)*M/(1-M),(1+A)*(T*T-A),(A-1)*M,-(T+A*Z)])
    for i in range(n-1):
        h=y[i+1]-y[i];p=F(y[i],X);q=F(y[i]+h/2,X+h/2*p);r=F(y[i]+h/2,X+h/2*q);u=F(y[i+1],X+h*r)
        X=X+h/6*(p+2*q+2*r+u);out.append(X[0])
    return np.array(out)
@njit
def sweep(w,L,rc,v,a0,k,SM):
    n=len(v);th=w*np.exp(L);A=a0;M=1.;Z=k;s=0.;r=rc;S=np.zeros(n);dw=np.zeros(n);dL=np.zeros(n);T0=-1/k;v0=0.;l0=np.exp(-L[0]);hit=-1
    for i in range(n):
        l=np.exp(-L[i]);dr=(v[i]-v0)*(l+l0)/2;ds=np.log1p(dr/r);r+=dr;T=th[i]
        p=(1+A)*(T0*T0-A);q=(A-1)*M;z=-T0-A*Z;B=A+ds*p;C=M+ds*q;D=Z+ds*z
        A+=ds*(p+(1+B)*(T*T-B))/2;M+=ds*(q+(B-1)*C)/2;Z+=ds*(z-T-B*D)/2
        s+=ds;S[i]=s
        if not (A<200):
            hit=i;break
        dw[i]=l*Z*M;dL[i]=A*M;T0=T;v0=v[i];l0=l
        if s>SM*1.2: 
            for j in range(i+1,n): S[j]=9.
            break
    return dw,dL,S,hit
def run(w,T,dt=.05,rec=None):
    L=np.zeros(n);w=w.copy();t=0.;hist=[]
    while t<T:
        ks=[];
        for c in (0,.5,.5,1):
            dw,dL,S,hit=sweep(w+(c*dt*ks[-1][0] if ks else 0),L+(c*dt*ks[-1][1] if ks else 0),np.exp(-t-c*dt),v,a0,k,SM)
            if hit>=0: return t,v[hit],hist
            ks.append((dw,dL))
        w=w+dt/6*(ks[0][0]+2*ks[1][0]+2*ks[2][0]+ks[3][0]);L=L+dt/6*(ks[0][1]+2*ks[1][1]+2*ks[2][1]+ks[3][1]);t+=dt
        if rec: hist.append((t,w.copy(),S.copy()))
    return None,None,hist
def noise(p,rng):
    ed=np.r_[0,v];m=(ed[1:]+ed[:-1])/2;d=np.diff(ed);x=rng.standard_normal(n);D=v[:,None]-m[None,:]
    return np.where(D>0,np.abs(D)**(p-.5),0)@(np.sqrt(d)*x)*np.sqrt(2*p)
if __name__=='__main__':
    b=bg();vv=np.r_[0,v];ms=lambda f:np.sqrt(np.cumsum(np.diff(vv)*f*f)/v)
    print('e =',e)
    t,_,h0=run(b,30,rec=1);print('background trapped in sigma<=%.2f before t=30:'%SM,t)
    for p,amp in ((.5,1),(1.,1),(1.5,20),(2.5,20)):
        res=[];dev=[];Lm=[]
        for sd in range(20):
            f=amp*noise(p,np.random.default_rng(sd));t,_,h=run(b+f,30,rec=1);res.append(t)
            F=ms(f)
            for (tt,w,S),(_,w0,S0) in list(zip(h,h0))[::20]:
                Y=ms(w-w0);ok=(S<.01)&(S>.001)&(tt<15)
                if ok.any(): dev.append(np.abs(Y[ok]/F[ok]-1).max());Lm.append((F[ok]*np.exp(a0*tt)).max())
        tr=[x for x in res if x is not None]
        print('amplitude',amp,'p=%.1f rate %.3f: trapped %d of 20, times %s; max|Y/F-1| for .001<sigma<.01: %.3f with e^gamma F up to %.2g'%(p,a0-p*(1-a0),len(tr),(round(min(tr),1),round(float(np.median(tr)),1),round(max(tr),1)) if tr else None,max(dev),max(Lm)),flush=True)
