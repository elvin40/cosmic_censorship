"""Referee codes. cone_series: Taylor series in s at C of the smooth exterior, order M (own derivation).
march: spectral march in log s from s0 with that series (independent of smooth_naked/ext.py).
rays: evolution in t on ingoing rays that leave the Taylor zone s<=s0; needs no assumption on w; reports trapped / naked / bounded."""
import numpy as np, numba as nb
from scipy.integrate import solve_ivp
P0=3.445452402
def dmat(n,P):
    k=np.fft.fftfreq(n,1/n)*2j*np.pi/P; k[n//2]=0; return np.real(np.fft.ifft(k[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0)),k
class Bad(Exception): pass
def series(ze,P,M=8):
    n=len(ze); D,k=dmat(n,P); N=np.linalg.solve(D-np.diag(1+ze**2),-np.ones(n))
    if N.min()<=0 or N.max()>1+1e-9: raise Bad
    K=[1/N]; Z=[ze]; a0=1/N-1; W=[np.ones(n)]; T=[np.linalg.solve(D-np.diag(a0),ze)]
    c=lambda X,Y,j:sum(X[i]*Y[j-i] for i in range(j+1))
    A=[a0]; cond=[]
    for j in range(1,M+1):
        th2=[c(T,T,i) for i in range(j)]; f=[th2[i]-A[i] for i in range(j)]
        K.append(c(K,f,j-1)/j); A.append(K[-1]); Z.append(-(c(A,Z,j-1)+T[j-1])/j)
        am=[A[i]-(i==0) for i in range(j)]; W.append(c(am,W,j-1)/j)
        Y=[c(A,T,i)+Z[i] for i in range(j)]+[sum(A[i]*T[j-i] for i in range(1,j+1))+Z[j]]
        S=sum(W[i]*Y[j-i] for i in range(j+1))+sum(W[i]*(j-i+1)*T[j-i+1] for i in range(2,j+1))
        T.append(np.linalg.solve(D-np.diag(a0-j*(1-a0)),S))
    a=a0; th=T[0]; B0=K[0]*th*(th**2-1)-a*th-ze
    return dict(n=n,P=P,k=k,K=np.array(K),Z=np.array(Z),W=np.array(W),T=np.array(T),a=a0,ab=a0.mean(),th=th,ze=ze,B0=B0,q=T[1],m=ze.mean(),m2=(ze**2).mean())
def pick(c,tol=1e-9):          # largest s0 with last two Taylor terms below tol
    s=.1
    while s>1e-5 and max(np.abs(c[x][-i]).max()*s**(len(c[x])-i) for x in 'KZWT' for i in (1,2))>tol: s*=.7
    return s
def march(c,smax=25.,rtol=1e-9,s0=None,kmax=1e4,full=False):
    n=c['n'];s0=s0 or pick(c); p=s0**np.arange(len(c['K'])); k=c['k']*(np.abs(np.fft.fftfreq(n,1/n))<n/3)
    y0=np.concatenate([np.log(p@c['K']),p@c['Z'],np.log(p@c['W']),p@c['T']])
    def f(l,y):
        s=np.exp(l);lk,ze,lw,th=y.reshape(4,n);a=np.expm1(lk);w=np.exp(lw);tt=np.real(np.fft.ifft(k*np.fft.fft(th)))
        return s*np.concatenate([th**2-a,-a*ze-th,a-1,(w*(a*th+ze)-tt)/(-np.expm1(lw))])
    e1=lambda l,y:y[:n].max()-np.log(kmax); e2=lambda l,y:y[2*n:3*n].max()+1e-6
    e1.terminal=e2.terminal=True
    if y0[2*n:3*n].max()>-1e-6: return 'w1',s0,0,None
    r=solve_ivp(f,[np.log(s0),np.log(smax)],y0,method='DOP853',rtol=rtol,atol=rtol/100,events=[e1,e2])
    why='trapped' if len(r.t_events[0]) else 'w1' if len(r.t_events[1]) else 'naked' if r.status==0 else 'fail'
    y=r.y[:,-1].reshape(4,n); tail=abs(np.fft.fft(y[3]))[n//4:n//3+1].max()/n
    return why,float(np.exp(r.t[-1])),float(1-np.exp(-r.y[:n].max())),(r if full else tail)
@nb.njit(cache=True)
def _f(s,th,m,K0,Z0,W0,s0,ds,dth,T0):
    # rays ordered inside->outside, s[0] nearest C; trapezoid with exponential integrators from s0; returns max kappa
    sp=s0;tp=T0;N=1/K0;z=Z0;lw=np.log(W0);a=K0-1;mk=K0
    for i in range(m):
        h=s[i]-sp;t=th[i];g=1+.5*(t*t+tp*tp);N=1/g+(N-1/g)*np.exp(-g*h);an=1/N-1;am=.5*(a+an);e=np.exp(-am*h)
        z=z*e-.5*h*(tp*e+t);lw+=(am-1)*h;w=np.exp(min(lw,30.));ds[i]=1-w;dth[i]=w*(an*t+z);a=an;sp=s[i];tp=t
        if 1/N>mk:mk=1/N
        if 1/N>1e3: return mk
    return mk
@nb.njit(cache=True)
def _rays(tab,s0,dt,nt,Tmax,gap,S,kmax,trace):
    # tab[2*nt,4]: K,Z,W,T at s0 at half steps
    m=0;cap=6000;s=np.zeros(cap);th=np.zeros(cap);d=[np.zeros(cap) for _ in range(8)];out=-1.;mk=0.;q=0;far=0.
    while q*dt<Tmax:
        j=2*(q%nt);A=tab[j];H=tab[j+1];E=tab[(j+2)%(2*nt)]
        while m>0 and s[0]<s0: s[:m-1]=s[1:m].copy();th[:m-1]=th[1:m].copy();m-=1
        if A[2]<1 and (m==0 or s[0]>s0*(1+gap)):
            if m+1>=cap: return 4,q*dt,far,mk
            s[1:m+1]=s[:m].copy();th[1:m+1]=th[:m].copy();s[0]=s0;th[0]=A[3];m+=1
        while m>0 and s[m-1]>S:
            m-=1
            if out<0: out=q*dt
        if out>=0 and q*dt>out+2*nt*dt: return 1,q*dt,far,mk
        k=_f(s,th,m,A[0],A[1],A[2],s0,d[0],d[1],A[3]);mk=max(mk,k)
        if m>0: far=max(far,s[m-1])
        if k>kmax: return 0,q*dt,far,mk
        sub=1+int(k*dt/.3); 
        if sub>1:   # large kappa: Euler-midpoint substeps with frozen boundary data
            hh=dt/sub
            for _ in range(sub):
                _f(s,th,m,A[0],A[1],A[2],s0,d[0],d[1],A[3]); k=_f(s+.5*hh*d[0],th+.5*hh*d[1],m,H[0],H[1],H[2],s0,d[2],d[3],H[3])
                if k>kmax: return 0,q*dt,far,mk
                for i in range(m): s[i]+=hh*d[2][i];th[i]+=hh*d[3][i]
        else:
            _f(s+.5*dt*d[0],th+.5*dt*d[1],m,H[0],H[1],H[2],s0,d[2],d[3],H[3])
            _f(s+.5*dt*d[2],th+.5*dt*d[3],m,H[0],H[1],H[2],s0,d[4],d[5],H[3])
            k=_f(s+dt*d[4],th+dt*d[5],m,E[0],E[1],E[2],s0,d[6],d[7],E[3])
            if k>kmax: return 0,q*dt,far,mk
            for i in range(m): s[i]+=dt/6*(d[0][i]+2*d[2][i]+2*d[4][i]+d[6][i]);th[i]+=dt/6*(d[1][i]+2*d[3][i]+2*d[5][i]+d[7][i])
        q+=1
        # rays may cross slightly by rounding: enforce order
        for i in range(1,m):
            if s[i]<s[i-1]: s[i]=s[i-1]
    return 2,q*dt,far,mk
def rays(c,dt=.01,gap=.03,Tmax=None,S=25.,kmax=200.,s0=None):
    s0=s0 or max(pick(c,1e-7),1e-4); P=c['P'];n=c['n'];nt=max(int(np.ceil(P/dt)),8);p=s0**np.arange(len(c['K'])); tt=np.arange(2*nt)*P/(2*nt)
    F=lambda g:np.real(np.exp(tt[:,None]*c['k'])@np.fft.fft(g))/n
    tab=np.stack([F(p@c[x]) for x in 'KZWT'],1).copy(); Tmax=Tmax or min(60/(1-min(c['ab'],.95)),400)+4*P
    o,t,f,mk=_rays(tab,s0,P/nt,nt,Tmax,gap,S,kmax,0); return ('trapped','naked','bounded','','overflow')[o],t,f,1-1/mk
