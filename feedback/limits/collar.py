"""Theorem C, exterior side. Cone data a=K, zeta=-k, theta=1/k (constant). Exterior data on the first cone: smooth, NOT self-similar: theta=1/k+b s+c s^2 (b,c random). Rays ds/dt=1-W, dtheta/dt=W(a theta+zeta).
Expected: theta tends to the smooth self-similar exterior and a trapped sphere (a>200) appears at its position s*. Reference: slope d theta/ds at C of the smooth exterior = (1+k^2)/(k^3(1-2k^2)) *(1-k^2)*... is not needed: two different random data must give the same limit."""
import numpy as np,numba as nb
@nb.njit(cache=True)
def solve(s,th,K,k,W,F):
    a=K;z=-k;l=0.;sp=0.;tp=1/k;n=len(s)
    for i in range(n):
        d=s[i]-sp;m=max(1,int(d/2e-4)+1) if a<20 else max(1,int(d*a/2e-3)+1);dd=d/m
        for q in range(m):
            t0=tp+(th[i]-tp)*q/m;t1=tp+(th[i]-tp)*(q+1)/m
            k1=(1+a)*(t0*t0-a);j1=-a*z-t0;A=a+dd*k1;Z=z+dd*j1;k2=(1+A)*(t1*t1-A);j2=-A*Z-t1;l+=dd*((a+A)/2-1);a+=dd*(k1+k2)/2;z+=dd*(j1+j2)/2
            if a>200: return i
        W[i]=np.exp(l);F[i]=W[i]*(a*th[i]+z);sp=s[i];tp=th[i]
    return n
def run(K,b,c,T,smax=.3,n=1500,dt=.01):
    k=K**.5;s=np.r_[np.geomspace(1e-13,.02,n),np.linspace(.02,smax,n)[1:]];th=1/k+b*s+c*s*s;W=np.zeros(2*n);F=W.copy();t=0;tr=[]
    while t<T:
        m=solve(s,th,K,k,W,F)
        if m<len(s): tr.append((t,s[m]));s=s[:m];th=th[:m]
        if len(s)<50: break
        s1=s+dt*(1-W[:len(s)]);t1=th+dt*F[:len(s)];W1=np.zeros(len(s));F1=W1.copy();m=solve(s1,t1,K,k,W1,F1)
        if m<len(s): tr.append((t+dt,s1[m]))
        s,th=(s+dt*(2-W[:len(s)]-W1)/2)[:m],(th+dt*(F[:len(s)]+F1)/2)[:m];g=s<smax;s,th=s[g],th[g];t+=dt
    return t,s,th,tr
rng=np.random.default_rng(0);o=[]
for K in (.1,.2,.3,1/3,.4):
    for r in range(3):
        b,c=rng.normal(size=2)*4;t,s,th,tr=run(K,b,c,14/(1-K));o=[np.interp(x,s,th) for x in (.005,.01,.02)] if s[-1]>.02 else [np.nan]*3
        print('K %.4f b %.2f c %.2f end t %.1f theta(.005,.01,.02) %.5f %.5f %.5f  last trapped s* %s'%(K,b,c,t,*o,'%.4f'%tr[-1][1] if tr else 'none'),flush=True)
